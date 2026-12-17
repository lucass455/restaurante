import sqlite3

BANCO = "restaurante.db"

def conectar():
    con = sqlite3.connect(BANCO)
    con.row_factory = sqlite3.Row
    return con

def criar_tabelas():
    con = conectar()
    con.execute("""
        CREATE TABLE IF NOT EXISTS cardapio (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            categoria TEXT NOT NULL,
            descricao TEXT NOT NULL,
            preco REAL NOT NULL,
            imagem_url TEXT,
            disponivel INTEGER DEFAULT 1
        )
""")
    
    con.execute("""
        CREATE TABLE IF NOT EXISTS pedidos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente TEXT NOT NULL,
            mesa TEXT NOT NULL,
            prato_id INTEGER NOT NULL,
            quantidade INTEGER NOT NULL,
            observacao TEXT,
            status TEXT DEFAULT 'Em preparo',
            FOREIGN KEY (prato_id) REFERENCES cardapio(id)
        )
    """)
    con.commit()
    con.close()

def popular_iniciais():
    con = conectar()
    total = con.execute("SELECT COUNT(*) FROM cardapio").fetchone()[0]
    if total == 0:
        iniciais = [
            (
                "Soupe à l'oignon",
                "Entradas",
                "Elaborada com abundância de cebolas fatiadas, manteiga, caldo de carne bovina, vinho branco seco, farinha de trigo, tomilho, fatias de pão baguete e queijo Gruyère ralado.",
                42.00,
                "https://cdn.deliway.com.br/blog/base/880/610/aa9/soupe-a-loignon.jpg",
                1
            ),
            (
                "Escargots",
                "Entradas",
                "Caracóis terrestres comestíveis servidos na própria concha com uma pasta abundante de manteiga, alho picado, salsinha fresca, chalota, sal e pimenta-do-reino.",
                68.00,
                "https://images.squarespace-cdn.com/content/v1/6109e64cfe878a0cad199515/6d6425b7-210b-4613-acc2-f703891efd4a/Untitled+design.jpg?format=300w",
                1
            ),
            (
                "Ratatouille",
                "Entradas",
                "Composto por berinjela, abobrinha, pimentões (vermelho e amarelo), tomates maduros, cebola e alho, refogados no azeite de oliva e temperados com ervas de Provence.",
                48.50,
                "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTAkPSW1mhkJlPHMc4Ei4ytLMzomK8lFBMWXa7MXEiR&s",
                1
            ),
            (
                "Croissant",
                "Padaria",
                "Produzido com uma massa folhada à base de farinha de trigo, manteiga em abundância, leite, água, açúcar, sal e fermento biológico.",
                16.00,
                "https://conteudo.imguol.com.br/c/entretenimento/7a/2022/04/26/croissant-1650997921922_v2_1170x540.jpg",
                1
            ),
            (
                "Quiche Lorraine",
                "Padaria",
                "Base de massa quebradiça (pâte brisée) e recheio feito com ovos, creme de leite fresco, pedaços de bacon defumado (lardons), noz-moscada e queijo Gruyère.",
                34.90,
                "https://encrypted-tbn2.gstatic.com/images?q=tbn:ANd9GcTc1_ZzXLzI9uuHYEzWUl43GC7eMQ8KZ4EaLVJsZkBQ5WG8laYZUlUgzycEACM",
                1
            ),
            (
                "Flamiche",
                "Padaria",
                "Recheada com talos de alho-poró fatiados, manteiga, creme de leite fresco, ovos inteiros, noz-moscada, sal e pimenta-do-reino, assada sobre massa folhada.",
                36.00,
                "https://encrypted-tbn1.gstatic.com/images?q=tbn:ANd9GcSvl2cWq1RSr5Jqh9BOMnj27Y5kPHTSiCufpQt79H00R-D_B8F7",
                1
            ),
            (
                "Boeuf bourguignon",
                "Pratos Principais",
                "Cubos de carne bovina cozidos no vinho tinto seco da Borgonha, bacon defumado, cebolas pérola, cogumelos-de-paris, cenoura, alho, caldo de carne e bouquet garni.",
                89.00,
                "https://encrypted-tbn1.gstatic.com/images?q=tbn:ANd9GcQK6x90sHhii9yD_9omECAJOJHUfS-KbCGMtYTJ0V62yCCfaxV3",
                1
            ),
            (
                "Coq au vin",
                "Pratos Principais",
                "Pedaços de frango preparados com vinho tinto seco, bacon em cubos, cogumelos, cebolinhas, alho, cenoura, caldo de galinha, manteiga e ervas aromáticas.",
                76.00,
                "https://encrypted-tbn2.gstatic.com/images?q=tbn:ANd9GcQ5iIGjlnCILbwfa903Q5aJnNUsyb8E7G8Fvna6atkPIZRTjJ0g",
                1
            ),
            (
                "Cassoulet",
                "Pratos Principais",
                "Feito com feijão-branco, confit de pato, linguiças de porco (saucisse de Toulouse), cortes de carne suína, tomate, alho, cebola, tomilho e louro.",
                94.00,
                "https://www.frenchentree.com/wp-content/uploads/2021/05/p082_French112-015.png",
                1
            ),
            (
                "Blanquette de veau",
                "Pratos Principais",
                "Carne de vitela em pedaços, caldo aromático de legumes, cenouras, cebolas, cogumelos-de-paris, manteiga, creme de leite fresco, gemas de ovos e suco de limão.",
                92.00,
                "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQB7Jo7ay64qhE6RnuCm8sCRsBgq_19VNW75-eEKJyQehtSEWKnc0tE6LiYWHc",
                1
            ),
            (
                "Steak frites",
                "Pratos Principais",
                "Corte nobre de carne bovina grelhado na manteiga e batatas em palito fritas, acompanhado tradicionalmente de manteiga temperada com ervas ou molho béarnaise.",
                84.50,
                "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR3ZeFKOiOByly3P0iapNDEsHYcnMXYfcxmKMDtsyWrDYI0b-yOkZ82jqPQ&s=10",
                1
            ),
            (
                "Crème brûlée",
                "Sobremesas",
                "Preparado com gemas de ovos, creme de leite fresco, açúcar e fava de baunilha, finalizado com uma camada crocante de açúcar maçaricado por cima.",
                32.00,
                "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSeJHkXAnIQiBOgtHFl4oN5MC_x6OTLURPw2ookLmErnpG8JhGX0Jym1X79E6MphsEakvE0mycqNxRcswXKXko5L_HJEBe-F7nmAXVVIyg&s=10",
                1
            ),
            (
                "Soufflé de chocolate",
                "Sobremesas",
                "Leva chocolate meio amargo derretido, manteiga, gemas e claras de ovos batidas em neve, açúcar e um toque de cacau em pó.",
                38.00,
                "https://cdn.deliway.com.br/blog/base/e02/e27/e04/souffle-de-chocolate.jpg",
                1
            ),
            (
                "Tarte tatin",
                "Sobremesas",
                "Torta invertida preparada com maçãs firmes caramelizadas na manteiga sem sal e açúcar, assada sob massa folhada ou quebradiça (pâte brisée).",
                34.00,
                "https://encrypted-tbn2.gstatic.com/images?q=tbn:ANd9GcQ_rfAgPm81U8HtGkNl1iJJrBVIfk-AUhn1ac1puoCQrlP5ZeWi",
                1
            ),
            (
                "Macaron",
                "Sobremesas",
                "Feito com farinha de amêndoas bem fina, açúcar de confeiteiro e merengue, unidos por recheios variados de ganache de chocolate, geleia de frutas ou buttercream.",
                24.00,
                "https://encrypted-tbn2.gstatic.com/images?q=tbn:ANd9GcQdkvIhwHWcBCQCRvypf_QEBboHAoVLdpoXadv13S9o30cP3XNW",
                1
            )
        ]
        con.executemany(
            """
            INSERT INTO cardapio (nome, categoria, descricao, preco, imagem_url, disponivel)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            iniciais
        )
        con.commit()
    con.close()

# --- CRUD CARDÁPIO ---
def listar_cardapio(categoria=None, termo=None):
    con = conectar()
    if categoria:
        dados = con.execute(
            "SELECT * FROM cardapio WHERE categoria = ? ORDER BY disponivel DESC, nome ASC",
            (categoria,)
        ).fetchall()
    elif termo:
        dados = con.execute(
            """
            SELECT * FROM cardapio 
            WHERE nome LIKE ? OR descricao LIKE ? OR categoria LIKE ?
            ORDER BY disponivel DESC, nome ASC
            """,
            (f"%{termo}%", f"%{termo}%", f"%{termo}%")
        ).fetchall()
    else:
        dados = con.execute("SELECT * FROM cardapio ORDER BY disponivel DESC, categoria ASC, nome ASC").fetchall()
    con.close()
    return dados

def buscar_prato_id(id):
    con = conectar()
    dado = con.execute("SELECT * FROM cardapio WHERE id = ?", (id,)).fetchone()
    con.close()
    return dado

def inserir_prato(nome, categoria, descricao, preco, imagem_url):
    con = conectar()
    con.execute(
        "INSERT INTO cardapio (nome, categoria, descricao, preco, imagem_url, disponivel) VALUES (?, ?, ?, ?, ?, 1)",
        (nome, categoria, descricao, preco, imagem_url)
    )
    con.commit()
    con.close()

def atualizar_prato(id, nome, categoria, descricao, preco, imagem_url, disponivel):
    con = conectar()
    con.execute(
        """
        UPDATE cardapio 
        SET nome = ?, categoria = ?, descricao = ?, preco = ?, imagem_url = ?, disponivel = ?
        WHERE id = ?
        """,
        (nome, categoria, descricao, preco, imagem_url, disponivel, id)
    )
    con.commit()
    con.close()

def excluir_prato(id):
    con = conectar()
    con.execute("DELETE FROM cardapio WHERE id = ?", (id,))
    con.commit()
    con.close()


# --- PEDIDOS / COZINHA ---
def inserir_pedido(cliente, mesa, prato_id, quantidade, observacao):
    con = conectar()
    con.execute(
        "INSERT INTO pedidos (cliente, mesa, prato_id, quantidade, observacao) VALUES (?, ?, ?, ?, ?)",
        (cliente, mesa, prato_id, quantidade, observacao)
    )
    con.commit()
    con.close()

def listar_pedidos():
    con = conectar()
    dados = con.execute("""
        SELECT p.id, p.cliente, p.mesa, p.quantidade, p.observacao, p.status,
               c.nome AS prato_nome, c.preco AS prato_preco
        FROM pedidos p
        JOIN cardapio c ON p.prato_id = c.id
        ORDER BY p.status ASC, p.id DESC
    """).fetchall()
    con.close()
    return dados

def concluir_pedido(id):
    con = conectar()
    con.execute("UPDATE pedidos SET status = 'Pronto' WHERE id = ?", (id,))
    con.commit()
    con.close()

criar_tabelas()
popular_iniciais()


