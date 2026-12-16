"""
Aplicador de Patch BPS (Zero Dependencias) — The Machine (PT-BR)
Uso:
  1. Coloque sua ROM original 'The Machine (U) [C].gbc' na mesma pasta e execute este script, OU
  2. Arraste o arquivo 'The Machine (U) [C].gbc' para cima de 'Aplicar_Traducao.bat', OU
  3. python aplicar_traducao.py "caminho/para/The Machine (U) [C].gbc"
"""

import os
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_BPS = os.path.join(HERE, "The Machine (PT-BR).bps")
LEGACY_BPS = os.path.join(HERE, "The Machine (PT-BR) [Legacy DA01EB3E].bps")
DEFAULT_OUT = os.path.join(HERE, "The Machine (PT-BR).gbc")


def decode_vlq(buf: bytes, pos: int) -> tuple[int, int]:
    data = 0
    shift = 1
    while True:
        x = buf[pos]
        pos += 1
        data += (x & 0x7F) * shift
        if x & 0x80:
            return data, pos
        shift <<= 7
        data += shift


def apply_bps(source: bytes, patch: bytes) -> bytes:
    if patch[:4] != b"BPS1":
        raise ValueError("Arquivo .bps invalido (cabecalho nao e BPS1).")
    patch_crc = struct.unpack("<I", patch[-4:])[0]
    if (zlib.crc32(patch[:-4]) & 0xFFFFFFFF) != patch_crc:
        raise ValueError("Arquivo .bps corrompido (CRC do patch nao confere).")

    pos = 4
    src_size, pos = decode_vlq(patch, pos)
    tgt_size, pos = decode_vlq(patch, pos)
    meta_size, pos = decode_vlq(patch, pos)
    pos += meta_size

    if len(source) != src_size:
        raise ValueError(
            f"Tamanho da ROM original incorreto: esperado {src_size} bytes, recebido {len(source)} bytes."
        )

    src_crc, tgt_crc = struct.unpack("<II", patch[-12:-4])
    actual_src_crc = zlib.crc32(source) & 0xFFFFFFFF
    if actual_src_crc != src_crc:
        raise ValueError(
            f"A ROM original nao corresponde a versao esperada!\n"
            f"  CRC32 esperado : 0x{src_crc:08X}\n"
            f"  CRC32 da sua   : 0x{actual_src_crc:08X}"
        )

    target = bytearray(tgt_size)
    out_off = 0
    src_rel = 0
    tgt_rel = 0
    end_actions = len(patch) - 12

    while pos < end_actions:
        data, pos = decode_vlq(patch, pos)
        mode = data & 3
        length = (data >> 2) + 1
        if mode == 0:
            target[out_off : out_off + length] = source[out_off : out_off + length]
            out_off += length
        elif mode == 1:
            target[out_off : out_off + length] = patch[pos : pos + length]
            pos += length
            out_off += length
        elif mode == 2:
            d, pos = decode_vlq(patch, pos)
            src_rel += (-1 if (d & 1) else 1) * (d >> 1)
            target[out_off : out_off + length] = source[src_rel : src_rel + length]
            src_rel += length
            out_off += length
        elif mode == 3:
            d, pos = decode_vlq(patch, pos)
            tgt_rel += (-1 if (d & 1) else 1) * (d >> 1)
            for _ in range(length):
                target[out_off] = target[tgt_rel]
                out_off += 1
                tgt_rel += 1

    if out_off != tgt_size:
        raise ValueError("Falha ao decodificar patch BPS (tamanho final divergente).")
    if (zlib.crc32(target) & 0xFFFFFFFF) != tgt_crc:
        raise ValueError("Erro de integridade na ROM gerada (CRC32 final nao confere).")
    return bytes(target)


def find_source_rom() -> str | None:
    if len(sys.argv) > 1 and sys.argv[1].strip():
        return os.path.abspath(sys.argv[1].strip().strip('"'))
    for name in ("The Machine (U) [C].gbc", "The Machine.gbc"):
        candidate = os.path.join(HERE, name)
        if os.path.isfile(candidate):
            return candidate
    for fname in os.listdir(HERE):
        if fname.lower().endswith(".gbc") and "pt-br" not in fname.lower():
            return os.path.join(HERE, fname)
    return None


def main() -> int:
    print("=== Patch de Traducao PT-BR - The Machine (GBC) ===")
    if not os.path.isfile(DEFAULT_BPS):
        print(f"[ERRO] Patch nao encontrado: {DEFAULT_BPS}")
        return 1

    src_path = find_source_rom()
    if not src_path or not os.path.isfile(src_path):
        print("[AVISO] ROM original 'The Machine (U) [C].gbc' nao encontrada nesta pasta.")
        print("Coloque sua ROM original legalmente adquirida aqui ou arraste-a sobre 'Aplicar_Traducao.bat'.")
        return 1

    print(f"Lendo ROM original : {src_path}")
    with open(src_path, "rb") as f:
        source = f.read()

    src_crc = zlib.crc32(source) & 0xFFFFFFFF
    bps_path = LEGACY_BPS if (src_crc == 0xDA01EB3E and os.path.isfile(LEGACY_BPS)) else DEFAULT_BPS
    print(f"Usando patch       : {os.path.basename(bps_path)}")
    with open(bps_path, "rb") as f:
        patch = f.read()

    try:
        patched = apply_bps(source, patch)
    except Exception as exc:
        print(f"[ERRO] {exc}")
        return 1

    out_path = os.path.join(os.path.dirname(src_path), "The Machine (PT-BR).gbc")
    with open(out_path, "wb") as f:
        f.write(patched)

    print(f"[OK] ROM traduzida gerada com sucesso!")
    print(f"Arquivo : {out_path}")
    print(f"Tamanho : {len(patched)} bytes (2 MB) | CRC32: 0x{zlib.crc32(patched) & 0xFFFFFFFF:08X}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
