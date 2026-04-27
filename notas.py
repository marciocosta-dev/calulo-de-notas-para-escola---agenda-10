from dataclasses import dataclass, field
from typing import List


# =========================================================
# EXCEÇÃO PERSONALIZADA
# =========================================================
class ValidationError(Exception):
    pass


# =========================================================
# FUNÇÕES DE VALIDAÇÃO
# =========================================================
def validar_nota(valor):
    """
    Valida valores de nota/média na escala 0 a 10.
    """
    if valor < 0 or valor > 10:
        raise ValidationError(
            "O valor deve estar entre 0 e 10."
        )
    return valor


def validar_percentual(valor):
    """
    Valida pesos percentuais entre 1 e 100.
    """
    if valor <= 0 or valor > 100:
        raise ValidationError(
            "O percentual deve estar entre 1 e 100."
        )
    return valor


# =========================================================
# MODELO DE AVALIAÇÃO
# =========================================================
@dataclass
class Avaliacao:
    peso: float
    nota: float


# =========================================================
# DISCIPLINA
# =========================================================
@dataclass
class Disciplina:
    nome: str
    media_minima: float
    avaliacoes: List[Avaliacao] = field(default_factory=list)

    def __post_init__(self):
        # Valida média mínima ao criar disciplina
        self.media_minima = validar_nota(self.media_minima)

    def adicionar_avaliacao(self, peso, nota):
        self.avaliacoes.append(
            Avaliacao(
                peso=validar_percentual(peso),
                nota=validar_nota(nota)
            )
        )

    def validar_pesos(self):
        soma = sum(av.peso for av in self.avaliacoes)

        if round(soma, 2) != 100:
            raise ValidationError(
                f"A soma dos pesos em {self.nome} deve ser 100%. Atual: {soma}%"
            )

    def calcular_media(self):
        self.validar_pesos()

        media = sum(
            av.nota * (av.peso / 100)
            for av in self.avaliacoes
        )

        return round(media, 2)

    def verificar_aprovacao(self):
        return (
            "Aprovado"
            if self.calcular_media() >= self.media_minima
            else "Reprovado"
        )


# =========================================================
# ALUNO
# =========================================================
@dataclass
class Aluno:
    nome: str
    turma: str
    disciplinas: List[Disciplina] = field(default_factory=list)

    def adicionar_disciplina(self, disciplina):
        self.disciplinas.append(disciplina)

    def gerar_relatorio(self):
        print("\n" + "=" * 60)
        print(f"RELATÓRIO DO ALUNO: {self.nome}")
        print(f"TURMA: {self.turma}")
        print("=" * 60)

        for disciplina in self.disciplinas:
            print(f"\nDisciplina: {disciplina.nome}")
            print(f"Média mínima para passar: {disciplina.media_minima}")

            for i, av in enumerate(disciplina.avaliacoes, start=1):
                print(
                    f"Avaliação {i}: Nota {av.nota} | Peso {av.peso}%"
                )

            print(f"Média Final: {disciplina.calcular_media()}")
            print(f"Situação: {disciplina.verificar_aprovacao()}")

        print("=" * 60)


# =========================================================
# PROGRAMA PRINCIPAL
# =========================================================
def main():
    print("=== SISTEMA DE MÉDIAS ESCOLARES ===\n")

    nome = input("Nome do aluno: ").strip()
    turma = input("Turma: ").strip()

    aluno = Aluno(nome=nome, turma=turma)

    qtd_disciplinas = int(input("\nQuantas disciplinas deseja cadastrar? "))

    for i in range(qtd_disciplinas):
        print(f"\n--- DISCIPLINA {i+1} ---")

        nome_disciplina = input("Nome da disciplina: ")

        media_minima = validar_nota(
            float(input("Média necessária para passar (0 a 10): "))
        )

        qtd_avaliacoes = int(
            input("Quantidade de avaliações/notas da disciplina: ")
        )

        disciplina = Disciplina(
            nome=nome_disciplina,
            media_minima=media_minima
        )

        pesos = []

        print("\n--- CADASTRO DOS PESOS ---")
        for j in range(qtd_avaliacoes):
            peso = float(
                input(f"Peso da avaliação {j+1} (%): ")
            )
            pesos.append(validar_percentual(peso))

        if round(sum(pesos), 2) != 100:
            raise ValidationError(
                f"A soma dos pesos deve ser 100%. Soma atual: {sum(pesos)}%"
            )

        print("\n--- CADASTRO DAS NOTAS ---")
        for j in range(qtd_avaliacoes):
            nota = float(
                input(f"Nota da avaliação {j+1}: ")
            )

            disciplina.adicionar_avaliacao(
                peso=pesos[j],
                nota=nota
            )

        aluno.adicionar_disciplina(disciplina)

    aluno.gerar_relatorio()


# =========================================================
# EXECUÇÃ0
# =========================================================
if __name__ == "__main__":
    try:
        main()
    except ValidationError as erro:
        print(f"\nErro de validação: {erro}")
    except Exception as erro:
        print(f"\nErro inesperado: {erro}")