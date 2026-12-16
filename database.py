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
                "Suco Natural de Laranja",
                "Bebidas",
                "Copo de 400ml espremido na hora, sem adição de açúcar.",
                11.00,
                "https://images.unsplash.com/photo-1613478223719-2ab802602423?w=600",
                1
            ),
            (
                "Brownie com Sorvete",
                "Sobremesas",
                "Brownie quente de chocolate meio amargo com bola de sorvete de creme e calda.",
                22.90,
                "https://images.unsplash.com/photo-1564355808539-22fda35bed7e?w=600",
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


