# Classificador de Documentos - LayoutLMv3

Classificador de documentos brasileiros (RG, CNH, CPF) usando LayoutLMv3.

## Estrutura

```
├── models/                  # Modelo treinado
├── scripts/
│   ├── infer.py             # Inferência / classificação
│   └── pdf_to_images.py     # Conversão PDF → imagens
├── data/
│   ├── train/               # Dados de treino (RG/, CNH/, CPF/)
│   └── val/                 # Dados de validação
├── train_colab.ipynb        # Notebook para treino no Google Colab
├── classificar.bat          # Classificar arquivo ou pasta
├── classificar_imagem.bat   # Classificar único arquivo
├── classificar_pasta.bat    # Classificar todos os arquivos de uma pasta
├── pdf_para_imagens.bat     # Converter PDF em imagens PNG
└── requirements_local.txt   # Dependências Python
```

## Pré-requisitos

- Python 3.10+
- [Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki) com idioma Português

## Instalação

```bash
pip install -r requirements_local.txt
```

## Uso

### Classificar documento(s)

```bash
# Arquivo único (imagem ou PDF)
python scripts/infer.py --model models --image documento.png

# Pasta inteira
python scripts/infer.py --model models --folder pasta/com/documentos

# Múltiplos arquivos
python scripts/infer.py --model models --image doc1.png doc2.pdf doc3.jpg
```

### Atalhos Windows (arrastar e soltar)

```
classificar.bat "caminho\do\arquivo.ou.pasta"
classificar_imagem.bat "caminho\da\imagem.png"
classificar_pasta.bat "caminho\da\pasta"
```

### Converter PDF em imagens

```bash
python scripts/pdf_to_images.py documento.pdf --dpi 300
```

## Treinamento

O treinamento é feito via [Google Colab](https://colab.research.google.com/) com GPU:

1. Abrir `train_colab.ipynb` no Colab
2. Selecionar runtime com **T4 GPU**
3. Executar as células em ordem
4. Baixar o modelo treinado e substituir na pasta `models/`

### Estrutura do dataset

```
dataset/
  RG/
    img1.png
    img2.png
  CNH/
    img1.png
  CPF/
    img1.png
```

## Modelo

O modelo classifica documentos em 3 categorias:

| Classe | Descrição        |
|--------|------------------|
| RG     | Registro Geral   |
| CNH    | Carteira Nacional de Habilitação |
| CPF    | Cadastro de Pessoa Física |

> **Nota:** O arquivo `model.safetensors` não está no repositório por exceder o limite do GitHub. Coloque-o manualmente na pasta `models/` após o treinamento.
