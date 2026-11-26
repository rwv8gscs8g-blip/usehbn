// SPDX-License-Identifier: AGPL-3.0-only
pub use crate::hashing::{check_sha256, normalize_hash, package_hash, sha256};
use crate::{FINGERPRINT, PUBLIC_KEY, Result, fail};
use ssh_key::{HashAlg, PublicKey, SshSig};

pub fn verify_signature(bytes: &[u8], pem: &[u8], namespace: &str) -> Result<()> {
    let key = PublicKey::from_openssh(PUBLIC_KEY.trim())?;
    if key.fingerprint(HashAlg::Sha256).to_string() != FINGERPRINT {
        return Err(fail(
            "A chave embutida não corresponde à impressão digital publicada.",
        ));
    }
    verify_with_key(bytes, pem, namespace, &key)
}

fn verify_with_key(bytes: &[u8], pem: &[u8], namespace: &str, key: &PublicKey) -> Result<()> {
    let sig = SshSig::from_pem(pem)?;
    // PublicKey::verify também confere chave e namespace; não confiar na chave do envelope.
    key.verify(namespace, bytes, &sig)
        .map_err(|_| fail("Assinatura SSHSIG inválida (conteúdo, chave ou namespace)."))
}

#[cfg(test)]
mod tests {
    use super::*;
    use ssh_key::{PrivateKey, private::Ed25519Keypair};
    #[test]
    fn embedded_fingerprint_matches() {
        let key = PublicKey::from_openssh(PUBLIC_KEY.trim()).unwrap();
        assert_eq!(key.fingerprint(HashAlg::Sha256).to_string(), FINGERPRINT);
        assert!(key.comment().is_empty());
    }

    #[test]
    fn sshsig_accepts_only_correct_key_namespace_and_bytes() {
        // Chaves sintéticas em memória; nenhuma chave privada do titular é usada.
        let key = PrivateKey::from(Ed25519Keypair::from_seed(&[42; 32]));
        let other = PrivateKey::from(Ed25519Keypair::from_seed(&[43; 32]));
        let sig = key
            .sign("usehbn-pacote", HashAlg::Sha512, b"pacote")
            .unwrap();
        let pem = sig.to_pem(ssh_key::LineEnding::LF).unwrap();
        assert!(
            verify_with_key(b"pacote", pem.as_bytes(), "usehbn-pacote", key.public_key()).is_ok()
        );
        assert!(
            verify_with_key(
                b"alterado",
                pem.as_bytes(),
                "usehbn-pacote",
                key.public_key()
            )
            .is_err()
        );
        assert!(
            verify_with_key(
                b"pacote",
                pem.as_bytes(),
                "usehbn-binarios",
                key.public_key()
            )
            .is_err()
        );
        assert!(
            verify_with_key(
                b"pacote",
                pem.as_bytes(),
                "usehbn-pacote",
                other.public_key()
            )
            .is_err()
        );
        assert!(verify_signature(b"pacote", pem.as_bytes(), "usehbn-pacote").is_err());
        assert!(verify_signature(b"pacote", b"invalido", "usehbn-pacote").is_err());
    }
}
