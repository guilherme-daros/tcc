# Monografia (Texto em LaTeX)

Fonte em LaTeX da monografia do Trabalho de Conclusão de Curso, intitulada *"Uma Análise da Eficiência Energética do Processamento em um Dispositivo IoT versus Processamento em um Servidor"*, formatada segundo o padrão da UFSC com a classe `ufsc-thesis` (baseada em `abnTeX2`).

## Estrutura

```text
thesis/
├── main.tex            # Documento LaTeX principal
├── mybibliography.bib  # Referências bibliográficas (BibLaTeX / Biber)
├── ufsc-thesis.cls     # Classe LaTeX para trabalhos acadêmicos da UFSC
├── ficha-cat.pdf       # Ficha catalográfica em PDF
├── imagens/            # Figuras e gráficos incluídos no texto (.eps / .png)
├── Template.md         # Documentação original da classe ufsc-thesis
└── template-antigo/    # Arquivos legados do template UFSC
```

## Compilação

Com uma distribuição LaTeX instalada (TeX Live com pacotes `abntex2`, `biblatex` e `biber`), compile a partir do diretório `thesis/`:

```bash
cd thesis
latexmk -pdf main.tex
```

Ou manualmente:

```bash
cd thesis
pdflatex main.tex
biber main
pdflatex main.tex
pdflatex main.tex
```

---

← [Voltar ao README principal](../README.md)
