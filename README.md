O ENEM (Exame Nacional do Ensino Médio) é uma prova com 180 questões, divididas em 4 matérias (Linguagens, Ciências Humanas, Ciências da Natureza e Exatas), cada uma delas tendo 45 questões + Redação.
Cada questão tem 5 alternativas, só uma sendo a correta, letra A, B, C, D e E, e o INEP garante que a quantia de vezes que a alternativa A, B, C, D e E sejam parecidas e, consequentemente, próximas de 9.
Assim eu formulei uma equação para achar um jeito relativamente interressante de calcular a probabilidade de cada alternativa estar certa com bases nas outras já respondidas.
A equação é garante pesos para cada letra, que variam a depender da quantia de vezes que a alternativa já foi assinalada. Assim as que menos foram assinaladas tem maiores chances de serem as corretas do que as que já
foram assinaladas várias vezes.

O programa em python que eu fiz calcula essa probabilidade conforme você insere as informações de quantas vezes você assinalou a letra A, B...  e então fala para você e cria um gráfico, que diz algumas coisas:
a quantidade de vezes que você já assinalou uma alternativa e a probabilidade dele ser a correta na próxima questão e, além disso, uma reta diz o quão próxima do valor ideal (estar certa 9 vezes) a alternativa está.
Após isso ele pergunta qual alternativa você assinalou e com base nisso ele entra em um loop, modificando o gráfico, te dizendo as probabilidades e recebendo sua resposta de qual você assinalou, até que ele ao calcular
quantas questões já foram respondidas chegue a 45.
