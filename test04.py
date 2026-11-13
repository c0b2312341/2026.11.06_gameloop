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

# #フロアデータ
# floor = [
#         # フロア1 5×5
#         [["B5", "R1", "R8", "G4", "G8"],
#         ["G5", "G1", "Y8", "B4", "B8"],
#         ["B2", "Y2", "Y4", "B1", "Y7"],
#         ["G2", "G6", "G9", "B9", "Y1"],
#         ["Y9", "Y5", "Y3", "B3", "Y0"]]
#         # フロア2
#         [[]]
#         # フロア3
#         [[]]
# ]
floor1 = [
    [
        {"card_color": "B", "card_num": 5},
        {"card_color": "R", "card_num": 1},
        {"card_color": "R", "card_num": 8},
        {"card_color": "G", "card_num": 4},
        {"card_color": "G", "card_num": 8},
    ],
    [
        {"card_color": "G", "card_num": 5},
        {"card_color": "G", "card_num": 1},
        {"card_color": "Y", "card_num": 8},
        {"card_color": "B", "card_num": 4},
        {"card_color": "B", "card_num": 8},
    ],
    [
        {"card_color": "B", "card_num": 2},
        {"card_color": "Y", "card_num": 2},
        {"card_color": "Y", "card_num": 4},
        {"card_color": "B", "card_num": 1},
        {"card_color": "Y", "card_num": 7},
    ],
    [
        {"card_color": "G", "card_num": 2},
        {"card_color": "G", "card_num": 6},
        {"card_color": "G", "card_num": 9},
        {"card_color": "B", "card_num": 9},
        {"card_color": "Y", "card_num": 1},
    ],
    [
        {"card_color": "Y", "card_num": 9},
        {"card_color": "Y", "card_num": 5},
        {"card_color": "Y", "card_num": 3},
        {"card_color": "B", "card_num": 3},
        {"card_color": "Y", "card_num": 0},
    ],
]


# 手数
# あとで

# 罫線
KEISEN = """
┌──┬──┬──┬──┬──┐
│  │  │  │  │  │
├──┼──┼──┼──┼──┤
│  │  │  │  │  │
├──┼──┼──┼──┼──┤
│  │  │  │  │  │
├──┼──┼──┼──┼──┤
│  │  │  │  │  │
├──┼──┼──┼──┼──┤
│  │  │  │  │  │
└──┴──┴──┴──┴──┘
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
    # ルールの表示
    print("ゲームルール")
    print("1. プレイヤーはダンジョンの最下層を目指す")
    print("2. プレイヤーは十字キーで移動する")
    print("3. プレイヤーは手札の色または数字と一致するマスにしか移動できない")
    print("4. プレイヤーが移動するたびに手札と移動先の情報が交換される")
    print("5. プレイヤーは3つのライフをもつ")
    print("6. プレイヤーは詰みの状況になるか敵に接触するとライフが1減る")
    print("7. プレイヤーがライフを失うとフロアがリセットされそのフロアの初めからになる")
    print("8. プレイヤーはライフをすべて失うとゲームオーバー")
    pass


# def check_result(hp):
#     # ゲームの結果を判定する
#     if hp < 0:
#         if floor == 3:
#             return "クリア"
#         pass
#     else:
#         return "ゲームオーバー"


def show_result(floor, result):
    # ゲームの結果を表示する
    print("ゲームの結果")
    print("プレイヤーの残りライフ:", Player.hp)
    print("要した手数:", Player.count_order)
    print("クリアしたフロアの数:", floor)
    print("結果", result)
    score = "S" if Player.hp == 3 and result == "クリア" else "A" if Player.hp == 2 and result == "クリア" else "B" if result == "クリア" else "C"
    print("評価:", score)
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

    def __init__(self, x, y):
        self.count_order = 0
        self.player_card = {"card_color": None, "card_num": None}
        super().__init__(x, y)
        
    def update_player_card(self, card_color, card_num):  # プレイヤー手札の更新
        self.player_card["card_color"] = card_color
        self.player_card["card_num"] = card_num
        self.count_order += 1
        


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
        self.enemy_range = enemy_range
        super().__init__()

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
    
    def __init__(self):
        self.floor = floor1
    def update_cell(self, x, y, color, num):
        self.floor[y][x]["card_color"] = color  # あとで
        self.floor[y][x]["card_num"] = num  # あとで
    def show_game_rule(self):  # ゲームルールを表示
        pass
    def show_floor_data(self, x, y):  # 現在のフロア情報を表示
        print("フロア表示予定")
        print(f"プレイヤー位置{x}, {y}")
        print(self.floor)
    def show_player_data(self):  # プレイヤー情報の表示
        print("プレイヤー情報表示予定")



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
    game = True  # 仮置き、falseでゲーム終了
    dungeon = Dungeon() # ダンジョン初期化
    
    player = Player(0, 0)   # プレイヤー初期化
    # enemy1 = Enemy()    # えねみー初期化
    # enemy2 = Enemy()
    # enemy3 = Enemy()
    # enemy_liset = [enemy1, enemy2, enemy3]

    # 終了判定

    while game and player.hp >= 0:  # ゲームループ
        dungeon.show_player_data()    # プレイヤー情報表示
        dungeon.show_floor_data(player.pos[0], player.pos[1])     # フロア情報表示
        

        # 移動処理
        if player.hp >= 0:  # あとで書き直す
            while True:
                # 入力検知
                print("（w/a/s/d）で移動入力してください")
                move_input = input("移動入力：")
                if move_input == "w":
                    dx = 0
                    dy = -1
                elif move_input == "a":
                    dx = -1
                    dy = 0
                elif move_input == "s":
                    dx = 0
                    dy = 1
                elif move_input == "d":
                    dx = 1
                    dy = 0
                # 移動可否判定
                print("debug", move_input)
                dx += player.pos[0]
                dy += player.pos[1]
                # print("debug", move_input)
                if 0 <= dx <= 4 and 0 <= dy <= 4:# 範囲制限
                    if dungeon.floor[dy][dx]:# 札制限、あとで
                        player.pos_update()# 移動処理
                        break
            # ここに敵移動処理
            # 接敵判定、処理、今回なし
                # player.hp_update()  # ライフ現象
                #         if player.hp == 0:
                #             game = False

        else:
            # 終了判定
            player.hp_update()  # ライフ現象
            if player.hp == 0:
                game = False
                break

    

gameloop()