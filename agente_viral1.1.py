# 1. Importando a biblioteca que acabamos de instalar
import google.generativeai as genai

# 2. Configurando a sua Chave de API
# AVISO DE SEGURANÇA: Eu coloquei a chave que você me enviou aqui para facilitar.
# NO ENTANTO, em projetos reais, NUNCA compartilhe sua chave de API publicamente.
# O ideal é usar variáveis de ambiente (como um arquivo .env) para esconder essa chave.
MINHA_CHAVE_API = "AIzaSyDUBMSvL2hHtegWXJJeAZzDqqosQESFk2c"
genai.configure(api_key=MINHA_CHAVE_API)
# 3. Configuração da API do Google usando o Cofre do Streamlit (Secrets)
# Em vez de escrever a chave aqui, o Streamlit vai buscar no servidor
MINHA_CHAVE_API = st.secrets["CHAVE_GOOGLE"] 
genai.configure(api_key=MINHA_CHAVE_API)
# 3. Definindo as configurações do nosso Agente
# Aqui criamos o "cérebro" do agente, dando a ele uma personalidade e regras.
instrucao_do_agente = """
Você é um especialista em marketing digital e criação de conteúdo viral para TikTok, Instagram Reels e YouTube Shorts.
Sua missão é receber um tema e criar um pacote de conteúdo completo e altamente engajador.

Para cada tema que você receber, você deve retornar EXATAMENTE a seguinte estrutura:

1. TÍTULO VIRAL: Crie 1 opção de título com gatilhos mentais (curiosidade, urgência, etc).
2. ROTEIRO (30 a 60 segundos): Um roteiro dividido por cenas. Pense em um "Gancho" inicial forte nos primeiros 3 segundos para reter a atenção.
3. PROMPTS DE IMAGEM: Para cada cena do roteiro, crie um prompt de comando em inglês (ideal para Midjourney/DALL-E/Leonardo AI) descrevendo o que deve aparecer na tela.
"""

# 4. Encontrando o modelo correto dinamicamente
# O erro pediu para usarmos 'ListModels'. Vamos fazer exatamente isso!
# O programa vai buscar na sua conta qual modelo 'flash' você tem acesso.
modelo_escolhido = "gemini-2.5-flash" # Valor padrão de segurança

try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            # Se encontrar a palavra 'flash' no nome do modelo, nós o escolhemos
            if 'flash' in m.name:
                # Limpa o nome removendo a parte 'models/' se ela existir
                modelo_escolhido = m.name.replace('models/', '')
                break
except Exception as e:
    print(f"Aviso ao buscar modelos: {e}")

# Inicializando o modelo de IA com o nome que encontramos automaticamente
modelo = genai.GenerativeModel(
    model_name=modelo_escolhido,
    system_instruction=instrucao_do_agente
)

# 5. Criando a função principal do programa
def criar_conteudo_viral():
    print("🤖 Olá! Eu sou o seu Agente de Conteúdo Viral.")
    print(f"🔧 (Modelo conectado: {modelo_escolhido})")
    print("-------------------------------------------------")
    
    # Pede para o usuário digitar o tema do vídeo
    tema = input("Qual é o tema do vídeo que você quer criar hoje? (Ex: Como economizar dinheiro, Curiosidades sobre o espaço): ")
    
    print("\n⏳ Pensando e criando o roteiro... Por favor, aguarde!")
    
    try:
        # Envia o tema para a Inteligência Artificial e aguarda a resposta
        resposta = modelo.generate_content(tema)
        
        # --- NOVO CÓDIGO: Salvando em arquivo .txt ---
        # Vamos formatar o nome do arquivo para usar o tema e trocar espaços por '_'
        nome_arquivo = f"roteiro_{tema.replace(' ', '_').lower()}.txt"
        
        # A função 'open' com o modo 'w' (write) cria o arquivo e permite escrever nele.
        # O 'encoding="utf-8"' garante que acentos no português funcionem perfeitamente!
        with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
            arquivo.write(f"--- ROTEIRO PARA: {tema.upper()} ---\n\n")
            arquivo.write(resposta.text)
        # ---------------------------------------------
        
        # Imprime a resposta gerada na tela
        print("\n✨ AQUI ESTÁ O SEU CONTEÚDO ✨\n")
        print(resposta.text)
        print("-------------------------------------------------")
        print(f"✅ Sucesso! O conteúdo também foi salvo no arquivo: {nome_arquivo}")
    
    except Exception as e:
        print("\n❌ Ops! Ocorreu um erro ao falar com a IA.")
        print(f"Detalhes do erro: {e}")
        print("Verifique se a sua chave de API está correta e se você tem acesso à internet.")

# 6. Executando o programa
if __name__ == "__main__":
    criar_conteudo_viral()