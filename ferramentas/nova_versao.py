#!/usr/bin/env python3
"""Registra uma versão a partir de site/index.html (única fonte do sistema).
Uso: python3 ferramentas/nova_versao.py 1.0.1 "o que mudou"
Atualiza o número no sistema, site/versao.txt, HISTORICO.md, a demonstração
e ../previa-w-consorcios.html (prévia para o artefato; não vai para o repositório)."""
import re, sys, datetime, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
if len(sys.argv) != 3 or not re.fullmatch(r"\d+\.\d+\.\d+", sys.argv[1]): sys.exit(__doc__)
ver, desc = sys.argv[1:]; hoje = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=3)).date()
def troca(t, padrao, novo):
    t, n = re.subn(padrao, lambda m: novo, t, flags=re.S); assert n == 1, (n, padrao); return t
p = R / "site/index.html"; t = p.read_text(encoding="utf-8")
t = troca(t, r'const VERSAO_SISTEMA = "[^"]*", VERSAO_DATA = "[^"]*";', f'const VERSAO_SISTEMA = "{ver}", VERSAO_DATA = "{hoje}";')
p.write_text(t, encoding="utf-8"); (R / "site/versao.txt").write_text(f"{ver} - {hoje:%d/%m/%Y}\n", encoding="utf-8")
d = troca(t, r'const NS = "_empresa", INICIO_LIMPO = true', 'const NS = "_demo", INICIO_LIMPO = false')
d = troca(d, r"<title>W Consórcios · Wagner Gestão de Consórcios", "<title>DEMONSTRAÇÃO · W Consórcios · Wagner Gestão de Consórcios")
(R / "demonstracao/W_Consorcios_DEMONSTRACAO.html").write_text(d, encoding="utf-8")
v = troca(d, r'<meta http-equiv="Content-Security-Policy"[^>]*>', "")
v = troca(v, r"\(function \(\) \{ try \{ if \(window\.top !== window\.self\).*?\}\)\(\);", "/* prévia: roda dentro da página do Claude */")
v = troca(v, r"\ndocument\.addEventListener\(\"DOMContentLoaded\", boot\);", '\ntry { localStorage.setItem("wg_bk_convite_demo", "nunca"); } catch (e) { /* */ }\nif (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else setTimeout(boot, 0);')
v = troca(v, r"<title>DEMONSTRAÇÃO[^<]*</title>", '<title>W Consórcios — versão atual</title><meta name="claude:search" content="Prévia do sistema de gestão W Consórcios com dados de exemplo: vendas de cotas, repasses dos bancos, comissões, contas a receber, DRE e CRM. Painel com menu lateral; o número da versão aparece no rodapé do menu.">')
(R.parent / "previa-w-consorcios.html").write_text(v, encoding="utf-8")
h = R / "HISTORICO.md"; cab = "# Histórico de versões\n\n"; velho = h.read_text(encoding="utf-8").removeprefix(cab) if h.exists() else ""
h.write_text(f"{cab}## {ver} — {hoje:%d/%m/%Y}\n{desc}\n\n{velho}", encoding="utf-8")
print("versão", ver, "pronta")
