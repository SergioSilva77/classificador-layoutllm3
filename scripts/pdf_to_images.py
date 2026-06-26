import argparse
import sys
from pathlib import Path

from PIL import Image


def pdf_to_images(pdf_path: str, dpi: int = 300, output_dir: str = None):
    import fitz

    pdf = Path(pdf_path)
    if output_dir:
        out = Path(output_dir)
    else:
        out = pdf.parent / pdf.stem

    out.mkdir(parents=True, exist_ok=True)

    doc = fitz.open(str(pdf))
    saved = []

    for i, page in enumerate(doc):
        zoom = dpi / 72
        mat = fitz.Matrix(zoom, zoom)
        pix = page.get_pixmap(matrix=mat)
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)

        filename = f"page_{i + 1:03d}.png"
        filepath = out / filename
        img.save(str(filepath), "PNG")
        saved.append(str(filepath))

    doc.close()
    return saved


def main():
    parser = argparse.ArgumentParser(
        description="Converter PDFs em imagens PNG"
    )
    parser.add_argument(
        "input",
        type=str,
        nargs="+",
        help="Arquivo(s) PDF ou pasta com PDFs",
    )
    parser.add_argument(
        "--dpi",
        type=int,
        default=300,
        help="DPI da imagem de saida (default: 300)",
    )
    parser.add_argument(
        "--output",
        type=str,
        default=None,
        help="Pasta de saida (default: mesma pasta do PDF com nome do arquivo)",
    )
    args = parser.parse_args()

    # Coletar PDFs
    pdfs = []
    for inp in args.input:
        p = Path(inp)
        if p.is_dir():
            pdfs.extend(sorted(p.glob("*.pdf")))
        elif p.suffix.lower() == ".pdf":
            pdfs.append(p)
        else:
            print(f"Ignorando (nao e PDF): {p}")

    if not pdfs:
        print("Nenhum PDF encontrado.")
        sys.exit(1)

    total = 0
    for pdf in pdfs:
        print(f"Convertendo: {pdf.name}")
        saved = pdf_to_images(str(pdf), dpi=args.dpi, output_dir=args.output)
        for s in saved:
            print(f"  -> {s}")
        total += len(saved)

    print(f"\nTotal: {total} pagina(s) de {len(pdfs)} PDF(s)")


if __name__ == "__main__":
    main()
