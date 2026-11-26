// SPDX-License-Identifier: AGPL-3.0-only
#![forbid(unsafe_code)]

pub mod archive;
pub mod crypto;
pub mod hashing;
pub mod install;
pub mod network;

pub type Result<T> = std::result::Result<T, Box<dyn std::error::Error>>;

pub fn fail(message: impl Into<String>) -> Box<dyn std::error::Error> {
    std::io::Error::other(message.into()).into()
}

pub const RELEASE: &str = "https://github.com/rwv8gscs8g-blip/usehbn/releases/download/v4.0.0";
pub const ZIP_NAME: &str = "usehbn-v4.0.0.zip";
pub const FINGERPRINT: &str = "SHA256:M7I0BUdYFErvGQjp+tL016D9j89pFQ5wS0qgbi/D6KQ";
pub const PUBLIC_KEY: &str = include_str!("../assets/titular.pub");
pub const NOTICE: &str = include_str!("../assets/aviso.txt");
pub const START: &str = include_str!("../assets/INICIO.md");
pub const MAX_ZIP: u64 = archive::MAX_ZIP_BYTES;
pub const MAX_METADATA: u64 = 1024 * 1024;
pub const MAX_SIGNATURE: u64 = 16 * 1024;
