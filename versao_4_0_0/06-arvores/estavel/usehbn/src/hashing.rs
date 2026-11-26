// SPDX-License-Identifier: AGPL-3.0-only
use crate::{Result, ZIP_NAME, fail};
use sha2::{Digest, Sha256};

pub fn sha256(bytes: &[u8]) -> String {
    format!("{:x}", Sha256::digest(bytes))
}

pub fn normalize_hash(value: &str) -> Result<String> {
    if value.len() != 64 || !value.bytes().all(|b| b.is_ascii_hexdigit()) {
        return Err(fail(
            "SHA-256 inválido: use exatamente 64 caracteres hexadecimais.",
        ));
    }
    Ok(value.to_ascii_lowercase())
}

pub fn check_sha256(bytes: &[u8], expected: &str) -> Result<()> {
    if sha256(bytes) != normalize_hash(expected)? {
        return Err(fail("SHA-256 diferente: pacote recusado, sem extração."));
    }
    Ok(())
}

pub fn package_hash(sums: &[u8]) -> Result<String> {
    let text = std::str::from_utf8(sums)?;
    let mut found = None;
    for line in text.lines() {
        if line.is_empty() {
            continue;
        }
        let (hash, name) = line
            .split_once("  ")
            .or_else(|| line.split_once(" *"))
            .ok_or_else(|| fail("SHA256SUMS: formato esperado é HASH, dois espaços, nome."))?;
        let hash = normalize_hash(hash)?;
        if name == ZIP_NAME {
            if found.is_some() {
                return Err(fail("SHA256SUMS contém o ZIP mais de uma vez."));
            }
            found = Some(hash);
        }
    }
    found.ok_or_else(|| fail("SHA256SUMS não contém usehbn-v4.0.0.zip."))
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn sha256_known_vector_and_mismatch() {
        let abc = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad";
        assert!(check_sha256(b"abc", abc).is_ok());
        assert!(check_sha256(b"abc", &abc.to_uppercase()).is_ok());
        assert!(check_sha256(b"abd", abc).is_err());
        assert!(check_sha256(b"abc", "1234").is_err());
        assert!(normalize_hash(&"g".repeat(64)).is_err());
    }

    #[test]
    fn sums_requires_exact_unique_package_entry() {
        let line = format!("{}  {}\n", sha256(b"zip"), ZIP_NAME);
        assert_eq!(package_hash(line.as_bytes()).unwrap(), sha256(b"zip"));
        assert!(package_hash(format!("{line}{line}").as_bytes()).is_err());
        assert!(package_hash(format!("{}  outro.zip\n", sha256(b"zip")).as_bytes()).is_err());
    }
}
