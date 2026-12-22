# Orientações para o Claude
- Falar em português, em linguagem simples. A dona do projeto é a Isabela (Global Consultoria).
- `site/index.html` é a única fonte do sistema. Nunca editar a demonstração à mão.
- Fluxo: alterar `site/index.html` > testar no Chrome (computador e celular) > `python3 ferramentas/nova_versao.py X.Y.Z "o que mudou"` > commit e push em `main` > atualizar a prévia (artefato "W Consórcios — versão atual") com `../previa-w-consorcios.html` (fica fora do repositório).
- Só publicar quando a Isabela aprovar a versão ("pode publicar"): rodar `bash ferramentas/publicar.sh`. Ele leva `main` para `producao` e copia o conteúdo de `site/` para a raiz da branch `hostinger`, que é a publicada pela Hostinger em `public_html`. Nunca editar `hostinger` à mão.
- "Qual versão está online?": ler `versao.txt` em `origin/hostinger` (e `site/versao.txt` em `origin/producao`) e comparar com `origin/main`.
- Não mudar `KEY`, `NS` ("_empresa") nem o endereço do site: os dados ficam no navegador de cada aparelho, presos a eles.
- Os dados ainda não são compartilhados entre aparelhos; isso exige banco de dados e login no servidor.
- Nunca colocar backups ou dados de clientes no repositório.
- Prévia (artefato privado da Isabela): https://claude.ai/artifact/UN9Z9SEejF3yyNyRTpRTUD (slug dd9aa27d-2808-4113-80c9-d68e18c8dec2). Atualizar sempre esse mesmo.
