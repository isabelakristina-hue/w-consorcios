# W Consórcios — Sistema de Gestão

Vendas de cotas, repasses dos bancos, comissões, contas a receber, DRE, CRM, relatórios, backup e segurança.
Desenvolvido por **Global Consultoria Empresarial**. Uso restrito: manter este repositório **privado**.

## Organização
| Pasta / arquivo | Conteúdo |
| --- | --- |
| `site/` | o que vai para a Hostinger (`index.html` é o sistema) |
| `demonstracao/` | versão com dados de exemplo; **não** vai para o ar |
| `icones/` e `LEIA-ME.txt` | uso no computador, sem internet |
| `HISTORICO.md` | o que mudou em cada versão |
| `ferramentas/` | scripts para registrar uma nova versão e para publicar |

## Branches
- **`main`**: versão atual do projeto, com os ajustes em andamento.
- **`producao`**: versão aprovada para o ar (cópia de `main` no momento da aprovação).
- **`hostinger`**: só os arquivos do site, já na raiz. É a branch que a Hostinger publica. Atualizada pelo script `ferramentas/publicar.sh`; não editar à mão.

## Hostinger
Branch `hostinger` · Deploy directory `public_html` · sem Node.js (site estático)

## Conferir a versão
O número aparece no rodapé do menu do sistema e em `versao.txt` no endereço do site.

**Não envie arquivos de backup para cá**: eles contêm dados de clientes.
