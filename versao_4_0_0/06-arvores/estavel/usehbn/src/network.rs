// SPDX-License-Identifier: AGPL-3.0-only
use crate::{RELEASE, Result, ZIP_NAME, fail};
use std::{io::Read, time::Duration};
use url::Url;

pub fn package_url(custom: Option<&str>) -> Result<String> {
    let canonical = format!("{RELEASE}/{ZIP_NAME}");
    if custom.is_some_and(|value| value != canonical) {
        return Err(fail(
            "--de aceita somente o endereço canônico do Release v4.0.0; espelhos não são aceitos.",
        ));
    }
    Ok(canonical)
}

fn allowed_url(url: &Url) -> bool {
    url.scheme() == "https"
        && url.username().is_empty()
        && url.password().is_none()
        && url.port().is_none()
        && url.fragment().is_none()
        && match url.host_str() {
            Some("github.com") => {
                url.as_str().starts_with(&format!("{RELEASE}/")) && url.query().is_none()
            }
            Some("release-assets.githubusercontent.com") => true,
            _ => false,
        }
}

pub fn download(initial: &str, limit: u64) -> Result<Vec<u8>> {
    let mut url = Url::parse(initial)?;
    // Nenhum redirect automático: cada destino passa pela mesma lista fixa.
    let agent: ureq::Agent = ureq::Agent::config_builder()
        .https_only(true)
        .max_redirects(0)
        .http_status_as_error(false)
        .proxy(None)
        .timeout_global(Some(Duration::from_secs(120)))
        .build()
        .into();
    for _ in 0..=5 {
        if !allowed_url(&url) {
            return Err(fail("Destino HTTPS fora da lista fixa; download recusado."));
        }
        let mut response = agent.get(url.as_str()).call().map_err(|_| {
            fail("Falha no download HTTPS; confira a rede e a disponibilidade do Release v4.0.0.")
        })?;
        match response.status().as_u16() {
            301 | 302 | 303 | 307 | 308 => {
                let next = response
                    .headers()
                    .get("location")
                    .ok_or_else(|| fail("Redirecionamento sem destino."))?
                    .to_str()?;
                url = url.join(next)?;
            }
            200 => {
                if let Some(length) = response.headers().get("content-length") {
                    let length: u64 = length.to_str()?.parse()?;
                    if length > limit {
                        return Err(fail("Download excede o tamanho permitido."));
                    }
                }
                let mut bytes = Vec::new();
                response
                    .body_mut()
                    .as_reader()
                    .take(limit + 1)
                    .read_to_end(&mut bytes)?;
                if bytes.len() as u64 > limit {
                    return Err(fail("Download excede o tamanho permitido."));
                }
                return Ok(bytes);
            }
            code => {
                return Err(fail(format!(
                    "Release indisponível: HTTP {code}. Nenhum pacote foi instalado."
                )));
            }
        }
    }
    Err(fail("Limite de redirecionamentos excedido."))
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn fixed_origin_and_https_redirect_policy() {
        assert!(package_url(None).is_ok());
        assert!(package_url(Some(&format!("{RELEASE}/{ZIP_NAME}"))).is_ok());
        for value in [
            "http://github.com/",
            "https://example.org/a.zip",
            "file:///a.zip",
        ] {
            assert!(package_url(Some(value)).is_err());
            assert!(!allowed_url(&Url::parse(value).unwrap()));
        }
        assert!(allowed_url(
            &Url::parse("https://release-assets.githubusercontent.com/a?signature=public").unwrap()
        ));
        for value in [
            "http://release-assets.githubusercontent.com/a",
            "https://github.com.evil.invalid/a",
            "https://release-assets.githubusercontent.com.evil.invalid/a",
            "https://github.com/other/repo",
            "https://release-assets.githubusercontent.com:444/a",
        ] {
            assert!(!allowed_url(&Url::parse(value).unwrap()), "{value}");
        }
        let mut with_credentials =
            Url::parse("https://release-assets.githubusercontent.com/a").unwrap();
        with_credentials.set_username("exemplo").unwrap();
        assert!(!allowed_url(&with_credentials));
        with_credentials.set_username("").unwrap();
        with_credentials
            .set_password(Some("valor-sintetico"))
            .unwrap();
        assert!(!allowed_url(&with_credentials));
    }
}
