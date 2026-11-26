// SPDX-License-Identifier: AGPL-3.0-only
use sha2::{Digest, Sha256};
use std::{env, fs, path::Path};

fn visit(path: &Path, names: &mut Vec<String>) {
    if path.is_dir() {
        for entry in fs::read_dir(path).expect("ler fontes") {
            visit(&entry.expect("entrada").path(), names);
        }
    } else {
        names.push(path.to_str().expect("caminho UTF-8").replace('\\', "/"));
    }
}

fn main() {
    println!("cargo:rerun-if-changed=src");
    println!("cargo:rerun-if-changed=assets");
    let mut names = Vec::new();
    for source in [
        "src",
        "assets",
        "tests",
        "Cargo.toml",
        "../Cargo.toml",
        "../Cargo.lock",
        "../usehbn-nucleo/Cargo.toml",
        "../usehbn-nucleo/src",
        "../usehbn-nucleo/dados",
        "build.rs",
    ] {
        visit(Path::new(source), &mut names);
    }
    names.sort();
    let mut digest = Sha256::new();
    for name in names {
        println!("cargo:rerun-if-changed={name}");
        let bytes = fs::read(&name).expect("fonte ou Cargo.lock ausente");
        digest.update((name.len() as u64).to_be_bytes());
        digest.update(name.as_bytes());
        digest.update((bytes.len() as u64).to_be_bytes());
        digest.update(bytes);
    }
    println!(
        "cargo:rustc-env=USEHBN_SOURCE_SHA256={:x}",
        digest.finalize()
    );
    println!(
        "cargo:rustc-env=USEHBN_BUILD_TARGET={}",
        env::var("TARGET").unwrap()
    );
    println!("cargo:rerun-if-env-changed=USEHBN_RUSTC_VERSION");
    let compiler = env::var("USEHBN_RUSTC_VERSION")
        .unwrap_or_else(|_| "não registrado; defina USEHBN_RUSTC_VERSION ao montar".into());
    println!("cargo:rustc-env=USEHBN_RUSTC={compiler}");
}
