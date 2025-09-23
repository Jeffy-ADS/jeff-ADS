# 🌟 Portfólio Pessoal - Jeffeson Brito

<div align="center">
  <img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django">
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5">
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" alt="CSS3">
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
</div>

## 📋 Sobre o Projeto

Portfólio pessoal moderno e responsivo desenvolvido com Django, apresentando minhas habilidades como **Analista e Desenvolvedor de Sistemas**. O projeto demonstra competências em desenvolvimento web, UI/UX design e tecnologias modernas.

### 🎯 Objetivo

Criar uma presença digital profissional que destaque:
- Experiência técnica e certificações
- Projetos e conquistas
- Habilidades em desenvolvimento web
- Facilitar contato com potenciais empregadores/clientes

## ✨ Funcionalidades

### 🏠 **Página Inicial (Home)**
- Design minimalista e elegante
- Animações suaves com CSS
- Links para redes sociais com efeitos hover personalizados
- Layout responsivo para todos os dispositivos

### 👤 **Página de Biografia (Portfólio)**
- Seção "Sobre Mim" com apresentação profissional
- **Carrossel infinito de habilidades técnicas** com animação CSS
- Grid de certificações com badges integrados do Credly
- Seção de conquistas e objetivos profissionais
- Call-to-action para contato

### 📞 **Página de Contato**
- **Animação de texto interativa** com efeitos 3D
- Formulário de contato funcional
- Links para redes sociais
- Design responsivo com efeitos visuais modernos

## 🛠️ Tecnologias Utilizadas

### Backend
- **Django 5.x** - Framework web Python
- **Python 3.11+** - Linguagem de programação

### Frontend
- **HTML5** - Estrutura semântica
- **CSS3** - Estilos avançados com:
  - Flexbox e Grid Layout
  - Animações e Transições
  - Gradientes e Sombras
  - Media Queries (Responsividade)
- **JavaScript ES6+** - Interatividade e animações

### Ferramentas e Integração
- **Credly API** - Exibição de certificações
- **Git** - Controle de versão
- **VS Code** - Editor de código

## 🎨 Características de Design

### 🌈 **Paleta de Cores**
- **Primária**: `#2c2c2c` (Grafite)
- **Secundária**: `#a08f7a` (Dourado suave)
- **Background**: `#f5f0eb` (Bege claro)
- **Accent**: Gradientes dinâmicos

### 🎭 **Animações e Efeitos**
- **Carrossel infinito** de habilidades técnicas
- **Letras animadas** com rotação 3D
- **Hover effects** personalizados por rede social
- **Scroll animations** com Intersection Observer
- **Loading animations** suaves

### 📱 **Responsividade**
- **Mobile First** approach
- Breakpoints: 480px, 768px, 1024px, 1200px+
- Grid adaptativo
- Tipografia responsiva (vw, rem)

## 🚀 Como Executar o Projeto

### Pré-requisitos
- Python 3.11+
- pip (gerenciador de pacotes Python)
- Git

### 1. Clone o repositório
```bash
git clone https://github.com/Jeffy-ADS/jeff-ADS.git
cd jeff-ADS
```

### 2. Crie um ambiente virtual
```bash
python -m venv venv

# Linux/Mac
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Execute as migrações
```bash
python manage.py migrate
```

### 5. Inicie o servidor de desenvolvimento
```bash
python manage.py runserver
```

### 6. Acesse o projeto
Abra seu navegador e acesse: `http://localhost:8000`

## 📁 Estrutura do Projeto

```
jeff-ADS/
├── 📁 core/                    # App principal
│   ├── 📁 templates/           # Templates HTML
│   │   ├── 📄 index.html       # Página inicial
│   │   ├── 📄 portfolio.html   # Biografia/Portfólio
│   │   └── 📄 contato.html     # Contato
│   ├── 📄 views.py             # Views da aplicação
│   ├── 📄 urls.py              # URLs do app
│   └── 📄 models.py            # Modelos de dados
├── 📁 jeff_ads/                # Configurações do projeto
│   ├── 📄 settings.py          # Configurações Django
│   ├── 📄 urls.py              # URLs principais
│   └── 📄 wsgi.py              # WSGI configuration
├── 📄 manage.py                # Gerenciador Django
├── 📄 requirements.txt         # Dependências Python
└── 📄 README.md                # Este arquivo
```

## 🎯 Páginas e Funcionalidades

### 🏠 **Home** (`/`)
- Apresentação pessoal minimalista
- Links para redes sociais:
  - 📸 [Instagram](https://www.instagram.com/j3ff3son/)
  - 🐙 [GitHub](https://github.com/Jeffy-ADS)
  - 💼 [LinkedIn](https://www.linkedin.com/in/jefferson-r-brito/)
  - 🖊️ [CodePen](https://codepen.io/Jeffeson-Brito)

### 👤 **Biografia** (`/portfolio/`)
- Seção "Sobre Mim"
- **Carrossel infinito de habilidades**:
  - 🖥️ Suporte Técnico
  - 🧩 Hardware
  - 🛠️ Troubleshooting
  - 💻 Sistemas Operacionais
  - 🌐 Redes
  - 💡 Programação
  - 🗣️ Comunicação
- Certificações digitais (Credly)
- Conquistas e objetivos

### 📞 **Contato** (`/contato/`)
- Animação "OLÁ!" interativa
- Formulário de contato
- Links para redes sociais

## 🔧 Configurações Especiais

### 🏆 **Integração Credly**
```html
<div data-iframe-width="150" 
     data-iframe-height="270" 
     data-share-badge-id="YOUR_BADGE_ID" 
     data-share-badge-host="https://www.credly.com">
</div>
```

### 🎠 **Carrossel de Habilidades**
- Animação CSS pura (sem JavaScript)
- Loop infinito automático
- Pausa no hover
- 14 cards (7 originais + 7 duplicados)
- Responsivo e acessível

### 🎭 **Animação de Letras**
```css
@keyframes rotate {
  0% { transform: rotateZ(0deg) rotateX(0deg); }
  50% { transform: rotateZ(180deg) rotateX(360deg); }
  100% { transform: rotateZ(360deg) rotateX(0deg); }
}
```

## 📊 Performance e SEO

- ✅ **Semantic HTML5**
- ✅ **Acessibilidade (ARIA labels)**
- ✅ **Meta tags otimizadas**
- ✅ **Responsivo (Mobile First)**
- ✅ **Loading otimizado**
- ✅ **CSS e JS minificados em produção**

## 🌐 Deploy

### Opções de Deploy
1. **Heroku** - Recomendado para Django
2. **Vercel** - Para sites estáticos
3. **Railway** - Alternativa moderna
4. **PythonAnywhere** - Específico para Python

### Configurações de Produção
```python
# settings.py
DEBUG = False
ALLOWED_HOSTS = ['seudominio.com']
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
```

## 🤝 Contribuição

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 👨‍💻 Autor

**Jeffeson Brito**
- 🌐 **Portfólio**: [Em desenvolvimento]
- 📧 **Email**: [jeffesonbrito@email.com]
- 💼 **LinkedIn**: [jefferson-r-brito](https://www.linkedin.com/in/jefferson-r-brito/)
- 🐙 **GitHub**: [Jeffy-ADS](https://github.com/Jeffy-ADS)
- 📸 **Instagram**: [@j3ff3son](https://www.instagram.com/j3ff3son/)

---

## 🎉 Agradecimentos

- **Django Community** - Framework excepcional
- **Credly** - Plataforma de certificações
- **GitHub** - Hospedagem de código
- **Inspiration** - Desenvolvedores da comunidade

---

<div align="center">
  <p>💻 Desenvolvido com ❤️ por <strong>Jeffeson Brito</strong></p>
  <p>🚀 <em>"Inteligência em soluções, resultados nos seus objetivos."</em></p>
</div>
