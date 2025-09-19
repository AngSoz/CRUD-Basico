# Simular gerenciado de tarefas

class Tarefa:
    def __init__(self, titulo, descricao, data, status="pendente"):
        self.titulo = titulo 
        self.descricao = descricao
        self.data = data 
        self.status = status
        
    def __str__(self):
        return f"Tarefa: {self.titulo} e {self.status}"

class TarefaPessoal(Tarefa):
    def __init__(self, titulo, descricao, data, status="pendente", prazo="Sem definição"):
        super().__init__(titulo, descricao, data, status)
        self.prazo = prazo
        
    def __str__(self):
        base_pai = super().__str__()
        return f"{base_pai} - {self.prazo}"
        
class TarefaTrabalho(Tarefa):
    def __init__(self, titulo, descricao, data, status="pendente", projeto="Geral", prioridade = "Média"):
        super().__init__(titulo, descricao, data, status)
        self.projeto = projeto
        self.prioridade= prioridade
        
    def __str__(self):
        base_pai = super().__str__()
        return f"{base_pai} - {self.projeto} e {self.prioridade}"


class GerenciamentoTarefas:
    
    def __init__(self):
        self.tarefas = []
    
    def add_tarefa(self, tarefa):
        self.tarefas.append(tarefa)
        print(f"Sucesso, tarefa acionada!")
    
    def buscar_tarefa(self, titulo):
        for task in self.tarefas: 
            if task.titulo.lower() == titulo.lower(): 
                return task
            
    def atualizar_tarefa(self, status, titulo_alvo):
        tarefa = self.buscar_tarefa(titulo_alvo)
        tarefa.status = status
        
        print(f"Tarefa: {tarefa.titulo} teve o seu status atualizado: {tarefa.status}")
        
    def remove_tarefa(self, titulo_alvo): 
        tarefa = self.buscar_tarefa(titulo_alvo)
        self.tarefas.remove(tarefa)
        print("Tarefa removida com sucesso")
        
    def listar(self):
        list_tarefas = []
        for i, item in enumerate(self.tarefas):
            list_tarefas.append(f"{i} - `{item}")
        return list_tarefas
        
    def __str__(self):
        return f"{self.tarefas}"
        
    
gerenciador = GerenciamentoTarefas()    
    
tfp1 = TarefaPessoal("Lavar Louça", "Lavar taças e pratos", "18/09/26", prazo="19/09/26")
gerenciador.add_tarefa(tfp1)

tfp2 = TarefaPessoal("Mercado", "Arroz, feijão, leite, chocolate", "18/09/26", prazo="20/09/26")
gerenciador.add_tarefa(tfp2)

tfp3 = TarefaPessoal("Ler livro", "Capitulo 10, 11, 12, 13", "18/09/26", prazo="22/09/26")
gerenciador.add_tarefa(tfp3)

tfp4 = TarefaPessoal("Serie", "netflix", "18/09/26", prazo="23/09/26")
gerenciador.add_tarefa(tfp4)



tff1 = TarefaTrabalho("Reunião", "Falar sobre a lógica do sistema", "18/09/26", prioridade="Média")
gerenciador.add_tarefa(tff1)

tff2 = TarefaTrabalho("Criar dash", "xpt", "18/09/26", prioridade="Alta")
gerenciador.add_tarefa(tff2)

tff3 = TarefaTrabalho("Daily", "xpt xpt lorem", "18/09/26", prioridade="Baixa")
gerenciador.add_tarefa(tff3)

tff4 = TarefaTrabalho("Planning", "xpt xpt lorem", "18/09/26")
gerenciador.add_tarefa(tff4)
    
    
print("Buscar Tarefa")
print(gerenciador.buscar_tarefa("Criar dash"))


print("\nAtualizar Tarefa")
gerenciador.atualizar_tarefa("Concluida", "Serie")    
        
print("\nBuscar Tarefa")
print(gerenciador.buscar_tarefa("Serie"))

print("\nRemover Tarefa")
print(gerenciador.remove_tarefa("Daily"))

print("\nListar todos objeto")
print(list(gerenciador.listar()))



