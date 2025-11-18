from utils import soma
from models import Paciente

def main():
    paciente = Paciente(1, "Ezequiel", "11328689980", 26, "48988324155");
    paciente2 = Paciente(2, "Tatiana", "11398789980", 36, "48988324155");

    #paciente.criar_tabela("clinica.db");

    #paciente.inserir("clinica.db");
    #paciente2.inserir("clinica.db");

    pacientes = paciente.listar_pacientes("clinica.db");

    # printa lista de pacientes
    for p in pacientes:
        print(p.__repr__());

if __name__ == "__main__":
    main()