from PIL import Image, ImageOps

def adquire_borda_preta_300px(arquivo_entrada, arquivo_saida):
    # Carrega a imagem ou GIF
    img = Image.open(arquivo_entrada)

    # Função para adicionar borda a um único quadro
    def adiciona_borda(quadro):
        # Converte para RGB para garantir consistência de cor
        quadro_rgb = quadro.convert('RGB')
        # Adiciona a borda preta
        quadro_com_borda = ImageOps.expand(quadro_rgb, border=300, fill='black')
        return quadro_com_borda

    # Processa cada quadro
    quadros_processados = []
    try:
        while True:
            quadros_processados.append(adiciona_borda(img))
            img.seek(img.tell() + 1)
    except EOFError:
        pass # Fim dos quadros

    # Salva os quadros processados de volta como um GIF
    if quadros_processados:
        quadros_processados[0].save(
            arquivo_saida,
            save_all=True,
            append_images=quadros_processados[1:],
            loop=0,
            duration=img.info.get('duration', 100) # Mantém a duração original
        )
        print(f"GIF processado e salvo em {arquivo_saida}")
    else:
        print("Erro: Nenhum quadro foi processado.")

# Uso:
adquire_borda_preta_300px('./download.gif', './dsaida_borda_300px.gif')