import cv2
import numpy as np

def gerar_paleta(bgr_base):
    largura = 200
    altura = 500
    faixas = 5
    altura_faixa = altura // faixas

    img = np.zeros((altura, largura, 3), dtype=np.uint8)

    cor_bgr = np.uint8([[list(bgr_base)]])   # shape (1,1,3)
    cor_hsv = cv2.cvtColor(cor_bgr, cv2.COLOR_BGR2HSV)[0, 0]

    valores_V = [50, 100, 150, 200, 255]

    for i, V in enumerate(valores_V):
        hsv_var = cor_hsv.copy()
        hsv_var[2] = V 

        bgr_var = cv2.cvtColor(
            np.uint8([[hsv_var]]), 
            cv2.COLOR_HSV2BGR
        )[0, 0]

        y_inicio = i * altura_faixa
        y_fim = (i + 1) * altura_faixa
        img[y_inicio:y_fim, :] = bgr_var

    return img

def main():
    print("Digite a cor base em BGR (0–255). Exemplo de azul: 255 0 0")
    b = int(input("B: "))
    g = int(input("G: "))
    r = int(input("R: "))

    paleta = gerar_paleta((b, g, r))

    cv2.imshow("Paleta de tons (BGR base -> V variando)", paleta)
    print("Pressione qualquer tecla para sair...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
