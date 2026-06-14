import fitz

doc = fitz.open()
page = doc.new_page()
page.insert_text((50, 50), "Nome: Yuri Franca\nEmail: yuri@email.com\nExperiencia: Nenhuma experiencia\nEducacao: Curso Python Santander Academy\nHabilidades: Python, Git, GitHub, APIs")
doc.save("curriculo_teste.pdf")
print("PDF criado!")
