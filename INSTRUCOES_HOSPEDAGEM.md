# Guia de Hospedagem Segura (GitHub + Railway)

Este guia explica como hospedar seu bot de forma segura, evitando que o GitHub revogue seu token.

## 1. O que foi alterado?
- **Arquivo `.env`**: Agora o seu token fica guardado aqui. **Este arquivo nunca deve ser enviado ao GitHub.**
- **Arquivo `.gitignore`**: Este arquivo diz ao GitHub para ignorar o `.env`. Assim, seu token fica seguro no seu computador.
- **Código (`airdrop_bot.py`)**: O código agora lê o token de uma "variável de ambiente" em vez de ter o texto direto no código.

## 2. Como subir para o GitHub
1. Crie um novo repositório no GitHub (pode ser público ou privado).
2. Na pasta do seu bot no seu computador, abra o terminal e use os comandos:
   ```bash
   git init
   git add .
   git commit -m "Configuração inicial segura"
   git branch -M main
   git remote add origin URL_DO_SEU_REPOSITORIO
   git push -u origin main
   ```
3. **Verifique:** No GitHub, o arquivo `.env` **NÃO** deve aparecer. Se ele não aparecer, seu token está seguro!

## 3. Como hospedar na Railway
1. Vá para o site da [Railway](https://railway.app/) e faça login com seu GitHub.
2. Clique em **"New Project"** -> **"Deploy from GitHub repo"**.
3. Selecione o repositório do seu bot.
4. **PASSO MAIS IMPORTANTE:**
   - Após selecionar o repo, vá na aba **"Variables"** do projeto na Railway.
   - Clique em **"Add Variable"**.
   - No campo **Variable Name**, coloque: `DISCORD_TOKEN`
   - No campo **Value**, coloque o seu token do Discord: `MTQ2MzI5OTEzMTQ3OTk0OTM2Mg.GPNHbm.pxgWOnfDDmvqIKtguq-DN0ttdehuttXfCU_9KU`
   - Clique em **Add**.
5. A Railway vai detectar o arquivo `Procfile` e o `requirements.txt` e iniciar o bot automaticamente.

## 4. Dicas Extras
- Se você mudar o token no futuro, basta alterar na aba **Variables** da Railway.
- O arquivo `requirements.txt` já inclui a biblioteca `python-dotenv` necessária para ler o token localmente.
