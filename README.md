# Photo to KMZ Exporter

[🇧🇷 Leia em Português](#-exportador-de-fotos-para-kmz---português)

A Python tool that automatically imports geotagged photos into a Google Earth KMZ file. Unlike traditional KML generators that just place a map pin, this tool uses scaled **thumbnails** of your photos as the placemark icons. When you click the thumbnail in Google Earth, a descriptive popup balloon opens revealing the full image, datetime, camera model, and coordinates.

## Features
- **EXIF Extraction**: Automatically extracts GPS coordinates, DateTime, and Camera Model from image metadata.
- **Thumbnail Generation**: Creates optimized low-resolution thumbnails to serve as Google Earth icons.
- **Self-contained KMZ**: Packages the KML structure, thumbnails, and original images into a single `.kmz` file.
- **Modular Architecture**: Built with scalability in mind (ready to be converted into a web app backend).

## Requirements
- Python 3.x
- Dependencies listed in `requirements.txt`:
  ```bash
  pip install -r requirements.txt
  ```

## Usage
1. Run the main script:
   ```bash
   python main.py
   ```
2. A folder selection dialog will appear. Select the folder containing your `.jpg` or `.jpeg` photos.
3. The script will process the images and generate a `photos_export.kmz` file in the same directory.
4. Open the `.kmz` file in Google Earth Desktop or Web.

---

# 🇧🇷 Exportador de Fotos para KMZ - Português

Uma ferramenta em Python que importa automaticamente fotos com geolocalização para um arquivo KMZ do Google Earth. Diferente dos geradores KML tradicionais que apenas colocam um alfinete, esta ferramenta usa **thumbnails** (miniaturas) das suas fotos como ícones do marcador no mapa. Ao clicar na thumbnail no Google Earth, um balão de descrição se abre exibindo a imagem completa, data, hora, modelo da câmera e as coordenadas exatas.

## Funcionalidades
- **Extração de EXIF**: Extrai automaticamente coordenadas GPS, data e hora, e modelo da câmera dos metadados da imagem.
- **Geração de Thumbnails**: Cria miniaturas otimizadas em baixa resolução para servir como ícones no Google Earth.
- **KMZ Auto-contido**: Empacota a estrutura KML, as miniaturas e as imagens originais em um único arquivo `.kmz`.
- **Arquitetura Modular**: Desenvolvido com escalabilidade em mente (preparado para ser o backend de uma aplicação web).

## Requisitos
- Python 3.x
- Instale as dependências listadas no `requirements.txt`:
  ```bash
  pip install -r requirements.txt
  ```

## Como Usar
1. Execute o script principal:
   ```bash
   python main.py
   ```
2. Uma janela de seleção de pastas aparecerá. Selecione a pasta que contém as suas fotos `.jpg` ou `.jpeg`.
3. O script vai processar as imagens e gerar um arquivo `photos_export.kmz` no mesmo diretório.
4. Abra o arquivo `.kmz` no Google Earth Desktop ou Web.
