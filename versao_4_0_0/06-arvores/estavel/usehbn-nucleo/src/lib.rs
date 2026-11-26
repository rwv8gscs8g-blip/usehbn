// SPDX-License-Identifier: AGPL-3.0-only
#![forbid(unsafe_code)]
//! Núcleo local sem rede e sem execução de conteúdo recebido.
//! Fonte: PLANO-EXUVIA-V4-J2.md, J1.2–J1.4.

pub mod reviews;
pub mod series;
pub mod storage;

pub type Result<T> = std::result::Result<T, String>;
pub const NOTICE: &str = "(não verificado — sem a ferramenta hbn)";
