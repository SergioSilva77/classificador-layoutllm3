import argparse
import sys
import time
from pathlib import Path

import torch
from PIL import Image
from transformers import LayoutLMv3Processor, LayoutLMv3ForSequenceClassification


def load_model(model_path: str):
    processor = LayoutLMv3Processor.from_pretrained(model_path)
    model = LayoutLMv3ForSequenceClassification.from_pretrained(
        model_path,
        torch_dtype=torch.float32,
    )
    model.to("cpu")
    model.eval()
    return processor, model


def image_from_pdf(pdf_path: str, dpi: int = 300) -> Image.Image:
    import fitz

    doc = fitz.open(pdf_path)
    page = doc[0]
    zoom = dpi / 72
    mat = fitz.Matrix(zoom, zoom)
    pix = page.get_pixmap(matrix=mat)
    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
    doc.close()
    return img


def classify(processor, model, image: Image.Image):
    inputs = processor(image, return_tensors="pt")
    with torch.no_grad():
        outputs = model(**inputs)
        logits = outputs.logits
        probs = torch.softmax(logits, dim=-1)
        pred_id = logits.argmax(-1).item()
        confidence = probs[0][pred_id].item()
        pred_label = model.config.id2label[pred_id]

    all_probs = {
        model.config.id2label[i]: probs[0][i].item()
        for i in range(len(model.config.id2label))
    }
    return pred_label, confidence, all_probs


def classify_batch(processor, model, image_paths: list[str]):
    results = []
    for path in image_paths:
        p = Path(path)
        if p.suffix.lower() == ".pdf":
            image = image_from_pdf(str(p))
        else:
            image = Image.open(p).convert("RGB")

        label, confidence, all_probs = classify(processor, model, image)
        results.append({
            "file": str(p),
            "label": label,
            "confidence": confidence,
            "all_probs": all_probs,
        })
    return results


def main():
    parser = argparse.ArgumentParser(
        description="LayoutLMv3 - Classificador de Documentos (CPU)"
    )
    parser.add_argument(
        "--model",
        type=str,
        required=True,
        help="Caminho para a pasta do modelo treinado",
    )
    parser.add_argument(
        "--image",
        type=str,
        nargs="+",
        help="Caminho para imagem(ns) ou PDF(s) para classificar",
    )
    parser.add_argument(
        "--folder",
        type=str,
        help="Classificar todas as imagens/PDFs de uma pasta",
    )
    parser.add_argument(
        "--dpi",
        type=int,
        default=300,
        help="DPI para conversao de PDF (default: 300)",
    )
    args = parser.parse_args()

    if not args.image and not args.folder:
        parser.error("Especifique --image ou --folder")

    # Coletar arquivos
    files = []
    if args.image:
        files.extend(args.image)
    if args.folder:
        folder = Path(args.folder)
        for ext in ["*.png", "*.jpg", "*.jpeg", "*.pdf"]:
            files.extend(str(p) for p in folder.glob(ext))
        files.sort()

    if not files:
        print("Nenhum arquivo encontrado.")
        sys.exit(1)

    # Carregar modelo
    print(f"Carregando modelo de: {args.model}")
    t0 = time.time()
    processor, model = load_model(args.model)
    print(f"Modelo carregado em {time.time() - t0:.1f}s (CPU)")
    print()

    # Classificar
    results = classify_batch(processor, model, files)

    # Exibir resultados
    print("-" * 60)
    for r in results:
        print(f"Arquivo: {r['file']}")
        print(f"  Classe: {r['label']}  |  Confianca: {r['confidence']:.1%}")
        print(f"  Probabilidades:")
        for cls, prob in sorted(r["all_probs"].items(), key=lambda x: -x[1]):
            bar = "#" * int(prob * 30)
            print(f"    {cls:>6s}: {prob:6.1%} {bar}")
        print("-" * 60)

    # Resumo
    print(f"\nTotal: {len(results)} arquivo(s) classificado(s)")


if __name__ == "__main__":
    main()
