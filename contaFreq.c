#include <stdio.h>

int main(int argc, char** argv)
{
	FILE *entrada;
	int c; int cont=0; //inicializa com 1 pq a ultima linha nao tem quebra, e sim EOF (end of felipe)
	int qtd[256] = {0};

	if(argc != 2)
	{
		fprintf(stderr,"Erro na chamada do comando.\n");
		fprintf(stderr,"Uso: %s [ARQUIVO ORIGEM] [ARQUIVO DESTINO].\n", argv[0]);
		return 1;
	}

	entrada = fopen(argv[1],"rb");
	if(!entrada)
	{
		fprintf(stderr,"Arquivo %s não pode ser aberto para leitura\n", argv[1]);
		return 1;
	}

	c = fgetc(entrada);
	if(c == EOF)
	{
	    printf("Nao tem linha kchorro");
	    return 0;
	}
	while(c != EOF)
	{
	    if(c == '\n')
	    {
	        cont++;
	    }
	    qtd[c]++;
		c = fgetc(entrada);
	}

	fclose(entrada);
	printf("Seu arquivo possui: %d linhas\n", cont + 1);
	int i = 65;
	int j = 97;
	while(i <=  90){
	    if(qtd[i] != 0){
	        printf("%c\t%d\n", i, qtd[i]);
	    }
	    i++;
	}
	while(j <=  122){
	    if(qtd[j] != 0){
	        printf("%c\t%d\n", j, qtd[j]);
	    }
	    j++;
	}
	return 0;
}