# Respostas das Questões 

## Q1 - E:
Os validadores, atualizaram os valores que os models aceitam, não adicionou colunas. Validadores servem como as regras que serão seguidas para a criação de objetos daquele Model. As validações funcionam também no admin porque são passadas diretamente nos Models, e admin já segue o que é definido nos models.

## Q2 - E:
CSRF atua contra atques de SQL injection. 

## Q4 - F:
O DeleteView é conigurado para excluir apenas quando recebe um POST, se ele excluisse com GET poderia ocorrer exclusões acidentais quando acontecessem edições ou envios de arquivos.

## Q5 - H:
i: Caso o usuário colocasse o endereço manualmente ele teria acesso a edição e exclusão.
ii: Guarda um número aleatório gerada para a sessão que está acessando o site, mesmo usuários não logados tem uma sessão. Os dados da sessão são salvas no servidor. 