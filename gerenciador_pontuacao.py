import json
from datetime import datetime

class GerenciadorPontuacao:
    def __init__(self, arquivo='pontuacoes.json'):
        self.arquivo = arquivo
        self.pontuacoes = self.carregar_pontuacoes()
    
    def carregar_pontuacoes(self):
        """Carrega as pontuações do arquivo JSON"""
        try:
            with open(self.arquivo, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            # Se o arquivo não existir, cria uma lista vazia
            return []
        except json.JSONDecodeError:
            # Se o arquivo estiver corrompido, cria uma lista vazia
            return []
    
    def salvar_pontuacao(self, nome, pontos, moedas=0, tempo_jogo=0):
        """Salva uma nova pontuação"""
        nova_pontuacao = {
            'nome': nome,
            'pontos': pontos,
            'moedas': moedas,
            'tempo': tempo_jogo,
            'data': datetime.now().strftime('%d/%m/%Y %H:%M:%S')
        }
        
        self.pontuacoes.append(nova_pontuacao)
        
        # Ordena por pontos (maior para menor)
        self.pontuacoes.sort(key=lambda x: x['pontos'], reverse=True)
        
        # Mantém apenas as top 10 pontuações
        self.pontuacoes = self.pontuacoes[:10]
        
        # Salva no arquivo
        with open(self.arquivo, 'w', encoding='utf-8') as f:
            json.dump(self.pontuacoes, f, indent=4, ensure_ascii=False)
    
    def obter_top_pontuacoes(self, limite=10):
        """Retorna as melhores pontuações"""
        return self.pontuacoes[:limite]
    
    def limpar_pontuacoes(self):
        """Limpa todas as pontuações"""
        self.pontuacoes = []
        with open(self.arquivo, 'w', encoding='utf-8') as f:
            json.dump(self.pontuacoes, f, indent=4, ensure_ascii=False)
