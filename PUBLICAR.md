# Publicar no GitHub Pages

1. Crie um repositório `lab-adk-nuclea` no GitHub. Confirme autorização para publicação pública; o material não contém credenciais nem endpoints reais.
2. Envie o conteúdo desta pasta para a raiz da branch `main` (incluindo `index.html`, `arquivos-lab.zip` e `.nojekyll`).
3. Settings > Pages > Build and deployment > Deploy from a branch > main / (root) > Save.
4. Abra o endereço exibido pelo GitHub Pages. Exemplo, se usar a conta cfbarbos: https://cfbarbos.github.io/lab-adk-nuclea/ (não publicado nem verificado).
5. Confira links de download, navegação e comandos.

Alternativa via git, em um repositório vazio já criado:

```bash
git init
git add .
git commit -m "Publish ADK workshop"
git branch -M main
git remote add origin https://github.com/SEU_USUARIO/lab-adk-nuclea.git
git push -u origin main
```
