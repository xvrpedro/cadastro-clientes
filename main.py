import json
ARQUIVO = "clientes.json"

class Cliente:
    def __init__(self, id, nome, email, telefone, endereco):
        # atributos privados
        self.set_id(id)
        self.set_nome(nome)
        self.set_email(email)
        self.set_telefone(telefone)
        self.set_endereco(endereco)


    # GETTERS (ACESSAR OS ATRIBUTOS)
    def get_id(self):
        return self._id

    def get_nome(self):
        return self._nome

    def get_email(self):
        return self._email

    def get_telefone(self):
        return self._telefone

    def get_endereco(self):
        return self._endereco

    # SETTERS (ALTERAR OS ATRIBUTOS)
    def set_id(self, id):
        self._id = int(id)

    def set_nome(self, nome):
        self._nome = nome

    def set_email(self, email):
        self._email = email

    def set_telefone(self, telefone):
        self._telefone = telefone

    def set_endereco(self, endereco):
        self._endereco = endereco

    def __str__(self):
        return (f"ID: {self._id} | Nome: {self._nome} | E-mail: {self._email} | "
                f"Telefone: {self._telefone} | Endereço: {self._endereco}")

    def to_dict(self):
        return {
            "id": self._id,
            "nome": self._nome,
            "email": self._email,
            "telefone": self._telefone,
            "endereco": self._endereco
        }

class Cadastro:
    def __init__(self):
        self.clientes = []

    def cadastrar_cliente(self):
        print("\n====== Cadastro de Cliente ======")
        id = input("\nDigite o ID do cliente: ")
        # verifica se o id é número
        if not str(id).isdigit() or int(id) in [int(cliente.get_id()) for cliente in self.clientes]:
            while True:
                if not str(id).isdigit():
                    print("ID inválido. Por favor, insira um ID válido (apenas números).\n")
                elif int(id) in [int(cliente.get_id()) for cliente in self.clientes]:
                    print("\nEste ID já está cadastrado. Por favor, insira um ID diferente.\n")

                id = input("Digite o ID do cliente: ")
                
                if str(id).isdigit() and int(id) not in [int(cliente.get_id()) for cliente in self.clientes]:
                    break

        nome = input("\nDigite o nome do cliente: ").strip()
        # verifica se o nome tem pelo menos 3 caracteres e é composto apenas por letras
        if not len(nome) >= 3 or not nome.replace(" ", "").isalpha():
            while True:
                print("Nome inválido. Por favor, insira um nome válido (mínimo 3 caracteres apenas letras).\n")
                nome = input("Digite o nome do cliente: ").strip()
                if len(nome) >= 3 and nome.replace(" ", "").isalpha():
                    break

        email = input("\nDigite o e-mail do cliente: ")
        # verifica se o email tem @ e .
        if "@" not in email or "." not in email or email in [cliente.get_email() for cliente in self.clientes]:
            while True:
                if "@" not in email or "." not in email:
                    print("E-mail inválido. Por favor, insira um e-mail válido.\n")
                elif email in [cliente.get_email() for cliente in self.clientes]:
                    print("\nEste e-mail já está cadastrado. Por favor, insira um e-mail diferente.\n")

                email = input("Digite o e-mail do cliente: ")

                if "@" in email and "." in email and email not in [cliente.get_email() for cliente in self.clientes]:
                    break
        
        telefone = input("\nDigite o telefone do cliente: ").strip()
        # verifica se o telefone tem apenas números e pelo menos 8 dígitos
        if not telefone.isdigit() or len(telefone) < 8 or telefone in [cliente.get_telefone() for cliente in self.clientes]:
            while True:
                if not telefone.isdigit() or len(telefone) < 8:
                    print("Telefone inválido. Por favor, insira um telefone válido (apenas números, mínimo 8 dígitos).\n")
                elif telefone in [cliente.get_telefone() for cliente in self.clientes]:
                    print("\nEste telefone já está cadastrado. Por favor, insira um telefone diferente.\n")

                telefone = input("Digite o telefone do cliente: ").strip()

                if telefone.isdigit() and len(telefone) >= 8 and telefone not in [cliente.get_telefone() for cliente in self.clientes]:
                    break
        
        endereco = input("\nDigite o endereço do cliente: ").strip()
        # verifica se o endereço tem pelo menos 4 caracteres
        if len(endereco) < 4:
            while True:
                print("Endereço inválido. Por favor, insira um endereço válido (mínimo 4 caracteres).\n")
                endereco = input("Digite o endereço do cliente: ").strip() 
                if len(endereco) >= 4:
                    break

        try:
            novo_cliente = Cliente(id, nome, email, telefone, endereco)
            self.clientes.append(novo_cliente)
            print("\n====== Cadastro Concluído! ======")
        except ValueError as e:
            print(f"\nErro ao cadastrar cliente: {e}")

    def listar_clientes(self):
        print("\n====== Clientes Cadastrados ======")
        if not self.clientes:
            print("\nNenhum cliente cadastrado.")
            return
        
        for cliente in self.clientes:
            print(cliente)

    def salvar(self, caminho):
        dados = [cliente.to_dict() for cliente in self.clientes]
        with open(caminho, 'w', encoding='utf-8') as arquivo:
            json.dump(dados, arquivo, ensure_ascii=False, indent=4)

    def carregar(self, caminho):
        try:
            with open(caminho, 'r', encoding='utf-8') as arquivo:
                dados = json.load(arquivo)
        except FileNotFoundError:
            return

        self.clientes = []
        for d in dados:
            cliente = Cliente(d["id"], d["nome"], d["email"], d["telefone"], d["endereco"])
            self.clientes.append(cliente)

class Menu:
    def __init__(self):
        self.cadastro = Cadastro()
        self.cadastro.carregar(ARQUIVO)

    def exibir_menu(self):
        while True:
            print("\nMenu:")
            print("[1] Cadastrar cliente")
            print("[2] Listar clientes")
            print("[3] Salvar clientes em arquivo JSON")
            print("[4] Sair")

            opcao = input("\nEscolha uma opção: ")

            if opcao == "1":
                self.cadastro.cadastrar_cliente()
            elif opcao == "2":
                self.cadastro.listar_clientes()
                input("\nPressione Enter para voltar ao menu... ")

            elif opcao == "3":
                self.cadastro.salvar(ARQUIVO)
                print("Clientes salvos em arquivo JSON.")
            elif opcao == "4":
                self.cadastro.salvar(ARQUIVO)
                print("Saindo...")
                break
            else:
                print("Opção inválida. Por favor, escolha uma opção válida.")

menu = Menu()
menu.exibir_menu()