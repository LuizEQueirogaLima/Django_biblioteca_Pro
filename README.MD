Sistema Bibliotecário 2.0 – Django

Buscando uma melhoria no sistema bibliotecário anterior, que teve seu desenvolvido puramente na programação Orientada a Objetos, decidi evoluir o projeto para uma aplicação web baseada na arquitetura MVT (Model, View, Template). O intuito deste projeto é documentar e demonstrar a evolução técnica, destacando a usabilidade em um cenário hipotético. O sistema simula o gerenciamento de uma biblioteca, oferecendo funcionalidades como, registro de obras no acervo virtual, a edição de dados, o controle de empréstimos, a aplicação de multas por atraso e a gestão de acesso individualizada para clientes e administradores.

Principais Tecnologias Utilizadas:
·	Python (Linguagem base)
·	Django (Framework Web)
·	SQLite3 (Banco de Dados embutido para desenvolvimento)
·	Bootstrap (Framework CSS para estilização e responsividade da interface)

A trajetória projeto: O inicio do desenvolvimento ocorreu através da criação de um ambiente virtual (venv), uma prática que é muito utilizada na Engenharia de software para - garantir o isolamento das ferramentas essenciais, evitando que atualizações globais quebrem a aplicação no futuro. O coração estrutural do projeto foi construído utilizando o Django, um framework abstrai e acelera o desenvolvimento web seguro.

Para a camada de persistência de dados (Model), adotei o SQLite3. A escolha se deu por sua facilidade de integração nativa com o Python, servindo perfeitamente como ambiente de desenvolvimento e teste. Contudo, o sistema vem sendo construído de um jeito a permitir uma migração futura de forma fluida para sistemas de banco de dados relacionais baseados em servidores, como PostgreSQL ou MySQL.

A configuração inicial abrangeu a estruturação das tabelas por meio das migrations, que traduzem a lógica POO para o banco de dados. Em seguida, o roteamento da aplicação (URLs) foi consolidado, resultando na construção da interface de usuário com a integração do Bootstrap, garantindo telas limpas, organizadas e responsivas logo na fase inicial do sistema.

Nesta ultima atualização, desenvolvi o módulo de autenticação do sistema, integrando o motor de segurança nativo do framework para gerenciar o registro e o controle de sessões. As interfaces de cadastro, login e logout foram construídas utilizando o Bootstrap, garantindo uma experiência de usuário dinâmica, responsiva e alinhada às melhores práticas de proteção de dados.



Próximos Passos: Nesta primeira versão, o foco principal ficou na fundação do projeto, estruturando todo o backend da aplicação e criando a interface de apresentação do acervo. Tendo essa base sólida, o planejamento para as próximas iterações inclui:

    1.	Autenticação e Autorização: Criar um sistema de login seguro para individualizar a sessão de cada cliente da biblioteca, utilizando as ferramentas nativas de proteção do Django. (Concluído)

    2.	Lógica Transacional de Empréstimos: Desenvolver as Views responsáveis por permitir que o usuário solicite o aluguel de um livro, subtraindo temporariamente a unidade do estoque geral de forma segura.

    3.	Rastreamento Temporal: Implementar o registro automático da data de saída e a previsão da data limite de devolução diretamente no banco de dados.

    4.	Motor de Cálculos Financeiros: Desenvolver uma lógica em segundo plano capaz de cruzar a data limite de devolução com o momento exato da entrega para calcular e gerar multas por atraso automaticamente.

    5.	Refinamento de Interface e UX: Aprimorar as telas de interação construindo um painel gerencial rico para os administradores e uma área de "Meus Livros" intuitiva para os clientes.


O projeto conta com um arquivo chamado Requirements que mostra todas as versões das ferramentas utilizadas nesse projeto.