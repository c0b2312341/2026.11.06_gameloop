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

def init_floor_data():
    # フロアデータの初期化
    pass
    
def init_dungeon_data():
    # ダンジョンデータの初期化
    pass

def init_player_data():
    # プレイヤーデータの初期化
    pass

def init_enemy_data():
    # 敵データの初期化
    pass

def init_finish():
    #終了条件の初期化
    pass

def show_game_rule():
    # ルールの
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
        super().__init__()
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
    def __init__(self, x, y, enemy_range):
        super().__init__()
        self.enemy_range = enemy_range

    def pos_update(self, dx, dy):
        # ここ、あとで特定処理
        self.pos = [self.enemy_range[i]]

# class Dungeon:
#     """
#     （定数）
#     max_order：最大移動数
#     （変数）
#     floor：面（dictで管理予定）
#     （関数）
#     init
#     update_cell_card：マス手札の更新
#     """
#     max_order = int
#     floor = dict
    
#     def __init__():
#         pass
#     def update_cell_card():
#         pass

# class DisplayDungeon(Dungeon):  # 継承
#     """
#     （定数）
#     （変数）
#     （関数）
#     show_game_rule：ゲームルールを表示
#     show_floor_data：現在のフロア情報を表示
#     show_player_data：プレイヤー情報の表示
#     """
#     def show_game_rule():  # ゲームルールを表示
#         pass
#     def show_floor_data():  # 現在のフロア情報を表示
#         pass
#     def show_player_data():  # プレイヤー情報の表示
#         pass

class Dungeon:
    max_order = int
    floor = dict
    
    def __init__():
        pass
    def update_cell_card():
        pass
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
    pass

class Story:
    """"""
    pass

def gameloop():  # あとで
    game = True  # 仮置き、falseでゲーム終了
    dungeon = Dungeon() # ダンジョン初期化
    
    player = Player()   # プレイヤー初期化
    enemy1 = Enemy()    # えねみー初期化
    enemy2 = Enemy()
    enemy3 = Enemy()
    enemy_liset = [enemy1, enemy2, enemy3]

    # 終了判定

    while game and player.hp >= 0:  # ゲームループ
        dungeon.show_player_data()    # プレイヤー情報表示
        dungeon.show_floor_data()     # フロア情報表示
        

        # 移動判定
        if player.hp >= 0:  # あとで書き直す
            # 入力検知
            print("（w/a/s/d）で移動入力してください")
            input("移動入力：")
            # 移動量変換処理、ここ
            player.pos_update   # 移動処理
            if player:# 接敵判定
                pass
        else:
            # 終了判定
            player.hp_update()  # ライフ現象
            if player.hp == 0:
                game = False
                break