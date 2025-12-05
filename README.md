Projetos de Computação Gráfica

Este repositório contém dois programas simples desenvolvidos para atividades de computação gráfica:

pallet_five_colors.py → Gera uma paleta de 5 tons baseados em uma cor BGR informada pelo usuário (OpenCV).

triangle.py → Exibe um triângulo RGB usando Pygame + OpenGL.

Instalação

1. Crie e ative um ambiente virtual (opcional, mas recomendado)
   python -m venv venv
   source venv/bin/activate # Linux/Mac
   venv\Scripts\activate # Windows

Instale as dependências

Com o ambiente ativo:

pip install -r requirements.txt

Como rodar cada arquivo

1. pallet_five_colors.py (OpenCV)

Este script pede ao usuário três valores B, G e R (0–255) e gera uma paleta com variações do canal V no espaço HSV.

Execute com:

python pallet_five_colors.py

Depois digite, por exemplo:

B: 255
G: 0
R: 0

Uma janela aparecerá com a paleta de 5 tons.

2. triangle.py (Pygame + OpenGL)

Este script abre uma janela com um triângulo utilizando as cores primárias RGB.

Execute com:

python triangle.py

A janela renderizará o triângulo até você fechá-la manualmente.

Tecnologias utilizadas

Python 3.x

OpenCV (cv2)

Numpy

Pygame

PyOpenGL
