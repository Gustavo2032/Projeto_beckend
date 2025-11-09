document.addEventListener("DOMContentLoaded", () => {
  // Animação suave ao scroll
  document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
    anchor.addEventListener("click", function (e) {
      e.preventDefault()
      const target = document.querySelector(this.getAttribute("href"))
      if (target) {
        target.scrollIntoView({ behavior: "smooth" })
      }
    })
  })

  // Validação de formulário de busca
  const searchForm = document.querySelector(".search-form")
  if (searchForm) {
    searchForm.addEventListener("submit", function (e) {
      const input = this.querySelector('input[name="q"]')
      if (!input.value.trim()) {
        e.preventDefault()
        alert("Por favor, digite um termo de busca")
      }
    })
  }

  // Efeito de hover em cards
  const cards = document.querySelectorAll(".category-card, .recipe-card")
  cards.forEach((card) => {
    card.addEventListener("mouseenter", function () {
      this.style.transition = "transform 0.3s ease"
    })
  })

  // Confirmação de deleção
  const deleteButtons = document.querySelectorAll(".btn-delete")
  deleteButtons.forEach((btn) => {
    btn.addEventListener("click", (e) => {
      if (!confirm("Tem certeza que deseja deletar esta receita?")) {
        e.preventDefault()
      }
    })
  })

  // Adicionar validação em formulários
  const forms = document.querySelectorAll("form")
  forms.forEach((form) => {
    form.addEventListener("submit", function (e) {
      const inputs = this.querySelectorAll("input[required], textarea[required], select[required]")
      let isValid = true

      inputs.forEach((input) => {
        if (!input.value.trim()) {
          isValid = false
          input.style.borderColor = "red"
        } else {
          input.style.borderColor = ""
        }
      })

      if (!isValid) {
        e.preventDefault()
        alert("Por favor, preencha todos os campos obrigatórios")
      }
    })
  })

  // Limpar erros ao digitar
  const inputs = document.querySelectorAll("input, textarea, select")
  inputs.forEach((input) => {
    input.addEventListener("input", function () {
      this.style.borderColor = ""
    })
  })
})
