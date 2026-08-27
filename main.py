def cadastrar(lista):
    while True:
        valor = input("Digite o número para cadastrar: ").strip().replace(",", ".")
        try:
            numero = float(valor)
            lista.append(numero)
            print(f"{numero} adicionado na lista com sucesso!")
            break
        except ValueError:
             print("Por favor, digite um número.")
             
def verificar_cadastro(lista):
    if not lista:
        print("Nenhum número foi cadastrado ainda. Volte ao menu e execute a função de Cadastrar.")
        return False
    
    return True

def analisar(lista):
    valores = len(lista)
    soma = sum(lista)
    media = sum(lista)/len(lista)
    maior = max(lista)
    menor = min(lista)
    pares = []
    impares = []
    decimais = []
    for i in lista:
        if i. is_integer():
            if i % 2 == 0:
                pares.append(i)
            else:
                impares.append(i)
        else:
            decimais.append(i)
    quant_pares = len(pares)
    quant_impares = len(impares)
    quant_decimais = len(decimais)
    return {
        "valores": valores,
        "soma": soma,
        "media": media,
        "maior": maior,
        "menor": menor,
        "pares": pares,
        "impares": impares,
        "quant_pares": quant_pares,
        "quant_impares": quant_impares,
        "decimais": decimais,
        "quant_decimais": quant_decimais
    }

def organizar(lista):
    while True:
        print("""
        [1] - CRESCENTE
        [2] - DECRESCENTE
        """)
        decisao = input("Como deseja organizar? ").strip().lower()
        
        if decisao in ("1", "crescente"):
            lista.sort()
            return "Organizado de forma Crescente com sucesso!"  
        elif decisao in ("2", "decrescente"):
            lista.sort(reverse = True)
            return "Organizado de forma Decrescente com sucesso!"
        else:
            print(f"{decisao} é inválido. Tente uma das opções abaixo.")

def procurar(lista):
    valor = input("Digite o valor que deseja procurar: ").strip().replace(",", ".") 
    try:
        n = float(valor)
    except ValueError:
        return f"Desculpe, mas {valor} não está cadastrado."
    contido = []
    for i in lista:
        if n == i:
            contido.append(i)
    if len(contido) >= 1:
        return f"{n} está cadastrado. E aparece {len(contido)} veze(s)"
    else:
        return f"{n} não está cadastrado, desculpe."

def remover(lista):
    valor = input("Digite o valor que deseja remover: ").strip().replace(",", ".")
    try:
        n = float(valor)
    except ValueError:
        return f"Desculpe, mas {valor} não está cadastrado."
    if n in lista:
        lista.remove(n)
        return f"Sucesso, {n} foi removido."
    else:
        return f"{n} não está cadastrado."


    

def main():
    cadastro = []
    print("SEJA BEM VINDO AO MENU")
    while True:
        print("=" * 40)
        print("[1] - Cadastrar")
        print("[2] - Visualizar")
        print("[3] - Analisar")
        print("[4] - Organizar")
        print("[5] - Procurar")
        print("[6] - Remover")
        print("[7] - Sair")
        escolha = input("Escolha uma opção: ").lower().strip()

        if escolha in ("cadastrar", "1"):
            cadastrar(cadastro)
            

        elif escolha in ("visualizar", "2"):
            if verificar_cadastro(cadastro) == True:
                print(f"""
                Aqui está o seu cadastro atual:
                {cadastro}
                """)
        elif escolha in ("analisar", "3"):
            if verificar_cadastro(cadastro) == True:
                print(f"""
                O seu cadastro possuí {analisar(cadastro)["valores"]}.
                A soma deles é igual a {analisar(cadastro)["soma"]},
                com uma média de {analisar(cadastro)["media"]},
                sendo seu maior valor: {analisar(cadastro)["maior"]}.
                E o menor é: {analisar(cadastro)["menor"]}
                Nele possui {analisar(cadastro)["quant_pares"]} números pares,
                são eles: {analisar(cadastro)["pares"]}.
                E {analisar(cadastro)["quant_impares"]} são ímpares,
                sendo eles: {analisar(cadastro)["impares"]}.
                No cadastro possuí {analisar(cadastro)["quant_decimais"]} números decimais,
                são eles: {analisar(cadastro)["decimais"]}.
                """)
        elif escolha in ("organizar", "4"):
            if verificar_cadastro(cadastro) == True:
                print(organizar(cadastro))
        elif escolha in ("procurar", "5"):
            if verificar_cadastro(cadastro) == True:
                print(procurar(cadastro))
        elif escolha in ("remover", "6"):
            if verificar_cadastro(cadastro) == True:
                print(remover(cadastro))
        elif escolha in ("sair", "s", "7"):
            print("Adeus!")
            print("Obrigado por utilizar o programa!")
            break
        else:
            print(f"{escolha} é inválida! Tente novamente.")
            


if __name__ == "__main__":
    main()