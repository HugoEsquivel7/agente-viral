# 1. Importando as bibliotecas
import streamlit as st
import streamlit.components.v1 as components
import google.generativeai as genai

# 2. Configurações Iniciais da Página Web
# Aqui definimos o título da aba do navegador e o ícone
st.set_page_config(page_title="Agente de Conteúdo", page_icon="🚀", layout="centered")

# 3. Configuração da API do Google (COLE SUA CHAVE AQUI)
MINHA_CHAVE_API = "AIzaSyBkR-SMYWuVIRpq1Zf053q5H7t8tlEG4LM"
genai.configure(api_key=MINHA_CHAVE_API)

# 4. Instruções do Agente
instrucao_do_agente = """
Você é um especialista em marketing digital e criação de conteúdo viral para TikTok, Instagram Reels e YouTube Shorts.
Sua missão é receber um tema e criar um pacote de conteúdo completo e altamente engajador.

Para cada tema, retorne EXATAMENTE a seguinte estrutura:
1. TÍTULO VIRAL: Crie 1 opção com gatilhos mentais.
2. ROTEIRO (30 a 60 seg): Dividido por cenas, com um gancho forte nos primeiros 3 segundos.
3. PROMPTS DE IMAGEM: Prompts em inglês para Midjourney/DALL-E para cada cena.
"""

# 5. Inicializando o Modelo de forma otimizada
# O @st.cache_resource faz com que o Streamlit não recarregue a IA toda vez que você clicar num botão, deixando o site muito mais rápido.
@st.cache_resource
def carregar_modelo():
    modelo_escolhido = "gemini-2.5-flash" # Valor padrão
    try:
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods and 'flash' in m.name:
                modelo_escolhido = m.name.replace('models/', '')
                break
    except:
        pass
    return genai.GenerativeModel(model_name=modelo_escolhido, system_instruction=instrucao_do_agente)

modelo = carregar_modelo()

# 6. CONSTRUINDO A INTERFACE VISUAL (FRONT-END)
st.title("🤖 Agente de Conteúdo Viral")
st.write("Crie roteiros irresistíveis e automatize sua produção de vídeos em segundos!")

# Caixa de texto na tela (O 'placeholder' é aquele texto cinza de exemplo que some quando você digita)
tema = st.text_input(
    "Qual é o tema do vídeo de hoje?", 
    placeholder="Ex: História de ninar sobre um ursinho corajoso em estilo 3D Pixar"
)

# Botão principal do site
if st.button("Gerar Conteúdo ✨"):
    # Se o usuário digitou algo na caixa de texto:
    if tema:
        # Mostra um ícone de carregamento girando enquanto a IA pensa
        with st.spinner("Pensando e criando a mágica... Por favor, aguarde!"):
            try:
                resposta = modelo.generate_content(tema)
                
                # Mensagem verde de sucesso
                st.success("Conteúdo gerado com sucesso!")
                
                # Exibe o texto gerado na tela com formatação bonita (markdown)
                st.markdown("### 🎬 Seu Roteiro:")
                st.write(resposta.text)
                
                # Prepara o texto para o arquivo de download
                conteudo_arquivo = f"--- ROTEIRO PARA: {tema.upper()} ---\n\n{resposta.text}"
                nome_do_arquivo = f"roteiro_{tema.replace(' ', '_').lower()}.txt"
                
                # Cria o botão de download mágico!
                st.download_button(
                    label="📥 Baixar Roteiro em .txt",
                    data=conteudo_arquivo,
                    file_name=nome_do_arquivo,
                    mime="text/plain"
                )
                
            except Exception as e:
                # Mensagem vermelha de erro caso a API falhe
                st.error(f"Ops! Ocorreu um erro ao falar com a IA: {e}")
    else:
        # Aviso amarelo se clicar no botão com a caixa vazia
        st.warning("Por favor, digite um tema na caixa de texto antes de gerar!")
        st.markdown("---") # Adiciona uma linha horizontal para separar o conteúdo

# 7. ÁREA DE MONETIZAÇÃO (ANÚNCIOS)
st.subheader("Publicidade")

# Aqui é onde você vai colar o código fornecido pela plataforma de anúncios no futuro.
# Por enquanto, criei um bloco HTML visual de exemplo para você ver como fica na tela.
codigo_do_anuncio = """
<div style="background-color: #f9f9f9; border: 2px dashed #cccccc; padding: 20px; text-align: center; border-radius: 8px;">
    <p style="color: #666666; font-family: Arial, sans-serif; margin: 0;">
        Espaço reservado para o seu anúncio (Google AdSense, etc.)<br>
        <em>Cole o script HTML/JS aqui!</em>
    </p>
</div>
"""

# A função components.html pega o texto acima e renderiza como uma página web real
components.html(codigo_do_anuncio, height=100)
st.markdown("---") 

# 7. ÁREA DE MONETIZAÇÃO (ANÚNCIOS)
st.subheader("Publicidade")

# Variável que guarda o código em HTML e JavaScript fornecido pelo Google AdSense
# ATENÇÃO: Substitua os 'ca-pub-XXXXX' e 'data-ad-slot' pelos números da sua conta AdSense!
codigo_do_adsense = """
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-0000000000000000"
     crossorigin="anonymous"></script>
<!-- Bloco de Anúncio Streamlit -->
<ins class="adsbygoogle"
     style="display:block"
     data-ad-client="ca-pub-0000000000000000"
     data-ad-slot="1234567890"
     data-ad-format="auto"
     data-full-width-responsive="true"></ins>
<script>
     (adsbygoogle = window.adsbygoogle || []).push({});
</script>
"""

# A função components renderiza o código acima. 
# Aumentamos o 'height' para 250 pixels para garantir que o banner caiba na tela.
components.html(codigo_do_adsense, height=250)
