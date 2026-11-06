import copy



# GROBAL
# ansiコード
BLACK = '\033[30m'
WHITE = '\033[37m'
GRAY = '\033[90m'
RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
BLUE = '\033[34m'
MAGENTA = '\033[35m'
CYAN = '\033[36m'
BRIGHT_RED = '\033[91m'
RESET = '\033[0m'

#フロアデータ
floor = [
        # フロア1 5×5
        [["B5", "R1", "R8", "G4", "G8"],
        ["G5", "G1", "Y8", "B4", "B8"],
        ["B2", "Y2", "Y4", "B1", "Y7"],
        ["G2", "G6", "G9", "B9", "Y1"],
        ["Y9", "Y5", "Y3", "B3", "Y0"]]
        # フロア2
        [[]]
        # フロア3
        [[]]
]

# 手数
# あとで

# 罫線
KEISEN = """
┌──┬──┬──┐
│  │  │  │
├──┼──┼──┤
│  │  │  │
└──┴──┴──┘
"""

#関数

def init_floor_data(floor_number):
    # フロアデータの初期化
    return copy.deepcopy(floor[floor_number - 1])
    
def init_dungeon_data():
    # ダンジョンデータの初期化
    pass

def init_player_data():
    # プレイヤーデータの初期化
    player = Player()
    return player

def init_enemy_data():
    # 敵データの初期化
    enemy = Enemy(
        x = 0,
        y = 0,
        enemy_range = {}
    )

    return enemy

def init_finish():
    #終了条件の初期化
    pass

def show_game_rule():
    # ルールの表示
    print("ルール")
    print("1. プレイヤーはダンジョンの最下層を目指す")
    print("2. プレイヤーは十字キーで移動する" )          
    print("3. プレイヤーは手札の色字と一致するマスにしか移動できる")
    print("4. プレイヤー移動するたに手札換される")
    print("5. プレイヤーは3つのライフを持つ")          
    print("6. プレイヤーは詰みの状況になるか敵に接触するとライフが1減る")       
    print("7. プレイヤーがライフを失うとフロアがリセットされそのの初めからになる")
    print("8. プレイヤーはライフをすべて失うとゲームオーバー")
    pass

def show_floor_data(floor_data):
    # 現在のフロア情報を表示
    for row in floor_data:
        print("┌" + "────┬" * (len(row) - 1) + "────┐")
        print("│", end="")

        for cell in row:
            print(f" {cell^2} │", end="")

        print()

    print("└" + "────┴" * (len(floor_data[0]) - 1) + "────┘")
    pass

def show_player_data():
    # プレイヤー情報の表示
    pass

def get_item():
    # アイテムの取得
    pass

def use_item():
    # アイテムの使用
    pass

def manage_enemy():
    # 敵の管理
    pass

def detect_press_key():
    # キー入力の検知
    pass

def check_moveable():
    # 移動可能かの判定
    pass

def move_player():
    # プレイヤーの移動
    pass

def sove_uno_dungeon(dungeon_grid, start_pos, goal_pos, initial_hand):
    # ダンジョンの解法
    pass

def update_floor():
    # フロアの更新
    pass

def check_result():
    # 結果の判定
    pass


#class


class Character:
    """
    （定数）
    （変数）
    pos：xy座標
    hp：ライフ（playerのみ使用）
    （関数）
    init
    pos_update：現在位置更新
    hp_update：ライフ更新（減少のみ）
    """

    def __init__(self, x, y):
        self.pos = [x, y]
        self.hp = 3

    def pos_update(self, dx, dy):
        self.pos[0] += dx
        self.pos[1] += dy

    def hp_update(self):
        self.hp -= 1

class Player(Character):  # characterから継承
    """
    （定数）
    （変数）
    count_order：現在のプレイヤー手数
    player_card：現座のプレイヤー手札（文字列）
    （関数）
    init
    update_count_order：プレイヤー手数の更新
    update_player_card：プレイヤー手札の更新
    """

    def __init__(self):
        super().__init__(0, 0) 
        self.count_order = 0
        self.player_card = {"card_color": None, "card_num": None}
        self.count_order += 1
        
    def update_player_card(self, card_color, card_num):  # プレイヤー手札の更新
        self.player_card["card_color"] = card_color
        self.player_card["card_num"] = card_num
        


class Enemy(Character):  # characterから継承
    """
    （定数）
    （enemy_body_length：予備用）
    （変数）
    enemy_range：敵の移動範囲（dictを予定）
    （関数）
    init
    pos_update：enemy_rangeを更新
    """
    enemy_body_length = 5
    enemy_range = dict
    def __init__(self, x, y, enemy_range):
        super().__init__(x, y)
        self.enemy_range = enemy_range
        self.enemy_body_length = 5

    def pos_update(self, dx, dy): 
        # ここ、あとで特定処理
        for i in self.enemy_range:
            self.pos = [self.enemy_range[i]]

class Dungeon:
    """
    （定数）
    max_order：最大移動数
    （変数）
    floor：面（dictで管理予定）
    （関数）
    init
    update_cell_card：マス手札の更新
    """
    max_order = int
    floor = dict
    
    def __init__():
        pass
    def update_cell_card():
        pass

class DisplayDungeon(Dungeon):  # 継承
    """
    （定数）
    （変数）
    （関数）
    show_game_rule：ゲームルールを表示
    show_floor_data：現在のフロア情報を表示
    show_player_data：プレイヤー情報の表示
    """
    def show_game_rule():  # ゲームルールを表示
        pass
    def show_floor_data():  # 現在のフロア情報を表示
        pass
    def show_player_data():  # プレイヤー情報の表示
        pass
    

class Item:
    """
    （定数）
    （変数）
    have_item：アイテム所持有無（真偽値）
    （関数）
    get_item：アイテムの取得、have_item更新
    use_item：アイテムの使用、have_item更新
    """

    def __init__(self):
        self.havae_item = False

    def get_item(self):
        self.have_item = True

    def use_item(self):
        if self.have_item:
            self.have_item = False

class Story:
    pass

def gameloop():  # あとで
    pass


"""
test

"""

dungeion = init_dungeon_data()
show_floor_data(dungeon["floor"])