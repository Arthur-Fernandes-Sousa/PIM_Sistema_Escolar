#include <stdio.h>
#include <string.h>

struct Aluno_nome {
    char nome[100];
    float np1;
    float np2;
    float nota_trabalho;
    float media;
};

int main() {
    struct Aluno_nome aluno_nome;
    FILE *arquivo;
    int qntd_alunos, i;

	//ai socorro

    arquivo = fopen("dados_alunos.txt", "a");
    if (arquivo == NULL) {
        printf("Não foi possível abrir o arquivo!\n");
        return 1;
    }
	//if (paola>arthur){} 
    printf("Quantos alunos deseja cadastrar?: ");
    while (scanf("%d", &qntd_alunos) != 1) {
        printf("Letras nao sao aceitas. Digite apenas numeros: ");
        while (getchar() != '\n');
    }
    getchar(); // limpa o ENTER

    for (i = 0; i < qntd_alunos; i++) {
        printf("\nNome do %d aluno: ", i + 1);
        fgets(aluno_nome.nome, sizeof(aluno_nome.nome), stdin);
        aluno_nome.nome[strcspn(aluno_nome.nome, "\n")] = '\0'; // tira o \n

        printf("Digite a primeira nota: ");
        scanf("%f", &aluno_nome.np1);

        printf("Digite a segunda nota: ");
        scanf("%f", &aluno_nome.np2);

        printf("Digite a nota do trabalho: ");
        scanf("%f", &aluno_nome.nota_trabalho);

        getchar(); // limpa o ENTER antes de ler o próximo nome

        aluno_nome.media = (aluno_nome.np1 + aluno_nome.np2 + aluno_nome.nota_trabalho) / 3.0;
        printf("Media final: %.1f\n", aluno_nome.media);

	//escreve os dados dos alunos
        fprintf(arquivo, "Nome: %s\n", aluno_nome.nome);
        fprintf(arquivo, "Prova 1: %.1f\n", aluno_nome.np1);
        fprintf(arquivo, "Prova 2: %.1f\n", aluno_nome.np2);
        fprintf(arquivo, "Trabalho: %.1f\n", aluno_nome.nota_trabalho);
        fprintf(arquivo, "Media final: %.1f\n", aluno_nome.media);
        fprintf(arquivo, "--------------------------\n");
    }

    fclose(arquivo);
    printf("\nTodos os dados foram salvos em 'dados_alunos.txt'\n"); //fim do programaaaaaaaaaaaaaaaaaa

    return 0;
}