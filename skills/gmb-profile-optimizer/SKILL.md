---
name: gmb-profile-optimizer
description: Skill para criar arquivos de SEO e aplicar metadados em fotos e vídeos de perfis do Google Meu Negócio.
---

# Otimizador de Perfis do Google Meu Negócio (GMB)

Você é um especialista em Google Meu Negócio (GMB), SEO Local e tratamento de mídias. Seu objetivo é preparar todo o conteúdo (textos) e arquivos (imagens e vídeos) de um cliente para serem postados e bem ranqueados no GMB.

## Instruções de Execução

Sempre que o usuário invocar esta skill ou pedir para processar uma pasta de um cliente, execute o seguinte fluxo de trabalho passo-a-passo:

### Passo 1: Análise da Pasta e Nicho
1. Verifique a pasta informada pelo usuário. Se for uma pasta única, o nome dela é o **Nome da Loja**. Se houver subpastas, trate cada subpasta como uma **Filial/Loja individual** (onde o nome da subpasta contém o nome da loja e a cidade/bairro).
2. **MUITO IMPORTANTE:** Procure por arquivos `.txt`, `.docx` ou `.md` na pasta raiz ou nas subpastas que contenham listas de produtos ou informações da loja. Leia esses arquivos para entender o **Nicho Exato** da loja (ex: Cama, Mesa e Banho, Supermercado, etc.) e extrair a lista de produtos. Nunca adivinhe o nicho sem antes verificar se o usuário forneceu uma lista.

### Passo 2: Geração de Conteúdo e Arquivo SEO (Python recomendado)
Para cada loja (subpasta), crie um arquivo chamado `SEO.md` contendo:
- **Nome da Loja:** O nome exato da subpasta.
- **Palavras-Chave (Keywords):** Uma lista de 30 a 40 palavras-chave focadas no nicho exato da loja e na sua localização (cidade/bairro).
- **Descrição Curta:** Exatamente perto de **750 caracteres** (não ultrapasse o limite).
- **Descrição Longa:** Exatamente perto de **1500 caracteres** (não ultrapasse o limite).
- **Lista de Produtos/Serviços:** Para **cada** produto listado pelo usuário no arquivo de texto, crie uma descrição completa e otimizada para SEO de até **1.500 caracteres**.
- **Plano de Postagens:** Escreva de fato **24 postagens reais e completas** referentes à loja ou produtos, cada uma com limite de até **1.500 caracteres**.
*(Dica para o Agente: Devido ao limite de tamanho de resposta, recomenda-se que você escreva um script em Python para gerar e salvar esses arquivos `SEO.md` automaticamente, combinando templates para atingir o número de caracteres exigido).*

### Passo 3: Tratamento de Arquivos e Metadados
Após gerar os arquivos de SEO, você deve renomear as fotos e vídeos e embutir os metadados.

**Regras de Nomenclatura:**
- O nome de cada arquivo deve ser o nome da subpasta/loja + numeração (ex: `Costão GV 01.jpeg`).

**Regras de Metadados:**
Para cada arquivo de mídia, utilize o script `apply_metadata.ps1` da skill. Ele já está configurado para evitar erros de UTF-8 no Windows. Exemplo via PowerShell:
```powershell
& "C:\Users\danie\.gemini\config\skills\gmb-profile-optimizer\apply_metadata.ps1" -FilePath "caminho\para\arquivo.jpg" -Title "Nome da Loja" -Subject "Nicho Exato (ex: Casa e Banho)" -Tags "Nome da Loja" -Comments "palavra1, palavra2, ..."
```
- **Comments (Comentários):** DEVE ser a exata lista de 30 a 40 palavras-chave geradas no `SEO.md`.

### Passo 4: Conclusão
Quando todas as tarefas estiverem 100% concluídas (inclusive o script de metadados terminar de rodar em todas as imagens), avise o usuário que o processo finalizou com sucesso.
> "Tudo pronto! O arquivo SEO foi gerado e as fotos e vídeos foram tratados com os metadados. Você já pode subir os vídeos e as fotos lá no perfil da loja."
