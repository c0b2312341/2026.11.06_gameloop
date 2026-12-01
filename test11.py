import copy

# ==========================================
# GLOBAL / ANSI CODE
# ==========================================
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

COLOR_MAP = {
    'R': RED,
    'G': GREEN,
    'B': BLUE,
    'Y': YELLOW,
}

# ==========================================
# FLOOR DATA
# ==========================================

def card(color, num, item=None):
    """カードデータを作成する"""
    data = {
        "card_color": color,
        "card_num": num
    }

    if item is not None:
        data["item"] = item

    return data


def init_floor_data():
    """3層分のフロアデータを初期化する"""

    floors = [   
        
        # # ----------------------------------
        # # 1層目
        # # ----------------------------------
        # {
        #     "size": [5, 5],
        #     # [0, -1] はマップの外側にあるスタート位置
        #     "start_pos": [0, -1],
        #     "goal_pos": [4, 4],
        #     "initial_hand": card("B", 0),
        #     "enemy_positions": None,
        #     "enemy_range": None,
        #     "enemy_length": None,

        #     "map": [
        #         [
        #             card("B", 5),
        #             card("R", 1),
        #             card("R", 8),
        #             card("G", 4),
        #             card("G", 8)
        #         ],
        #         [
        #             card("G", 5),
        #             card("G", 1),
        #             card("Y", 8),
        #             card("B", 4),
        #             card("B", 8)
        #         ],
        #         [
        #             card("B", 2),
        #             card("Y", 2),
        #             card("Y", 4),
        #             card("G", 9),
        #             card("Y", 7)
        #         ],
        #         [
        #             card("G", 2),
        #             card("G", 6),
        #             card("G", 9),
        #             card("B", 9),
        #             card("Y", 1)
        #         ],
        #         [
        #             card("Y", 9, card("R", 7)),
        #             card("Y", 5),
        #             card("Y", 3),
        #             card("B", 3),
        #             card("Y", 0)
        #         ]
        #     ]
        # },

        # # ----------------------------------
        # # 2層目
        # # ----------------------------------
        #   {
        #     "size": [3, 5],
        #     "start_pos": [0, -1],
        #     "goal_pos": [4, 1],
        #     "initial_hand": card("Y", 1),
        #     "enemy_positions": None,
        #     "enemy_range": None,
        #     "enemy_length": None,

        #     "map": [
        #         [
        #             card("Y", 2),
        #             card("R", 3),
        #             card("R", 2),
        #             card("R", 7),
        #             card("B", 1)
        #         ],
        #         [
        #             card("Y", 3),
        #             card("G", 3),
        #             card("G", 7),
        #             card("B", 7),
        #             card("R", 0)
        #         ],
        #         [
        #             card("Y", 4),
        #             card("Y", 6),
        #             card("R", 6),
        #             card("B", 6),
        #             card("B", 1)
        #         ]
        #     ]
        # },

        # ----------------------------------
        # 3層目
        # ----------------------------------
        {
            "size": [6, 6],
            "start_pos": [1, 5],
            "goal_pos": [4, 0],
            "initial_hand": card("R", 6),
            "enemy_positions": None,
            "enemy_range": [                                # list、[[座標1, 座標2, 座標3, 座標4......], [], []]と、経路全て
            [
                [3, 5], [4, 5], [5, 5], [5, 4],
                [5, 3], [5, 2], [5, 1], [5, 0], [4, 0],
                [3, 0], [2, 0], [1, 0], [0, 0], [0, 1],
                [0, 2], [0, 3], [0, 4], [0, 5], [1, 5],
                [2, 5],],
            [
                [3, 0], [2, 0], [1, 0], [0, 0], 
                [0, 1], [0, 2], [0, 3], [0, 4], [0, 5],
                [1, 5], [2, 5], [3, 5], [4, 5], [5, 5],
                [5, 4], [5, 3], [5, 2], [5, 1], [5, 0],
                [4, 0], ],
            [
                [3, 1], [3, 2], [3, 3], [2, 3], [2, 2], [2, 1], ],
            ],
            "enemy_length": [5, 5, 2],                      # [5, 5, 3]と、各体長
            
            "map": [
                [
                    card("B", 8),
                    card("R", 8),
                    card("R", 9),
                    card("Y", 7),
                    card("G", 0),
                    card("B", 7)
                ],
                [
                    card("Y", 8),
                    card("R", 4),
                    card("Y", 9),
                    card("Y", 2),
                    card("G", 6),
                    card("B", 3)
                ],
                [
                    card("B", 4),
                    card("G", 4),
                    card("G", 9),
                    card("G", 2),
                    card("Y", 6),
                    card("G", 3)
                ],
                [
                    card("R", 1),
                    card("B", 2),
                    card("B", 1),
                    card("G", 1),
                    card("Y", 1),
                    card("R", 3)
                ],
                [
                    card("Y", 1),
                    card("R", 2),
                    card("G", 5),
                    card("Y", 5),
                    card("Y", 9),
                    card("R", 6)
                ],
                [
                    card("Y", 4),
                    card("R", 6),
                    card("R", 5),
                    card("B", 5),
                    card("B", 9),
                    card("B", 6)
                ]
            ]
        }
    ]

    return floors


# ==========================================
# DISPLAY
# ==========================================

def show_game_rule():
    print("==========================================")
    print("              ゲームルール")
    print("==========================================")
    print("1. ★のゴールを目指す")
    print("2. W/A/S/Dで上下左右に移動する")
    print("3. 手札の色または数字が一致する隣接マスに移動できる")
    print("4. 移動先のカードと手札が交換される")
    print("5. Iキーで所持アイテムを使用する")
    print("6. ライフは3つ。敵との接触や詰みで1つ減る")
    print("7. ライフを失うと現在のフロアが初期状態に戻る")
    print("8. Qキーでゲームを終了できる")
    print("==========================================\n")


def show_result(player, current_floor, result):
    print("\n==========================================")
    print("                ゲーム結果")
    print("==========================================")
    print("残りライフ:", player.hp)
    print("要した手数:", player.count_order)
    print("到達フロア:", current_floor)
    print("結果:", result)

    if result == "クリア":
        score = "S" if player.hp == 3 else "A" if player.hp == 2 else "B"
    else:
        score = "C"

    print("評価:", score)
    print("==========================================")


# ==========================================
# CLASSES
# ==========================================

class Character:
    def __init__(self, x=0, y=0):
        self.pos = [x, y]
        self.hp = 3

    def hp_update(self):
        self.hp -= 1


class Player(Character):
    def __init__(self, x=0, y=0):
        super().__init__(x, y)
        self.count_order = 0
        self.player_card = {
            "card_color": None,
            "card_num": None
        }

    def update_player_card(self, card_color, card_num):
        self.player_card["card_color"] = card_color
        self.player_card["card_num"] = card_num


class Enemy(Character):
    def __init__(self, x, y, enemy_range):
        super().__init__(x, y)
        self.enemy_range = enemy_range

        # 表示用に、次の場所の取得
        index = self.enemy_range.index(self.pos)
        next_index = (index + 1) % len(self.enemy_range)
        self.next_pos = list(self.enemy_range[next_index])

        
    def update_enemy_pos(self):
        # posの更新
        index = self.enemy_range.index(self.pos)
        next_index = (index + 1) % len(self.enemy_range)
        self.pos = list(self.enemy_range[next_index])

        # next_posの更新
        index = self.enemy_range.index(self.next_pos)
        next_index = (index + 1) % len(self.enemy_range)
        self.next_pos = list(self.enemy_range[next_index])

class Dungeon:
    def __init__(self):
        # 初期状態を保存するデータ
        self.floor_data = init_floor_data()

        # 実際のプレイ中に変更されるマップデータ
        self.floors = copy.deepcopy(self.floor_data)

        self.current_floor = 1
        self.set_floor_info()

    def set_floor_info(self):
        """現在のフロアの初期情報を設定する"""

        data = self.floor_data[self.current_floor - 1]

        self.start_pos = list(data["start_pos"])
        self.goal_pos = list(data["goal_pos"])
        self.initial_hand = dict(data["initial_hand"])

    def get_map(self):
        """現在のフロアのマップを取得する"""
        return self.floors[self.current_floor - 1]["map"]

    def update_cell_card(self, x, y, card_data):
        """マップ上のカードを更新する"""
        self.get_map()[y][x] = card_data

    def reset_current_floor(self):
        """現在のフロアだけを初期状態に戻す"""

        index = self.current_floor - 1

        self.floors[index] = copy.deepcopy(
            self.floor_data[index]
        )

        self.set_floor_info()

    def next_floor(self):
        """次のフロアへ進む"""

        if self.current_floor >= len(self.floor_data):
            return False

        self.current_floor += 1

        self.reset_current_floor()

        return True

    def show_floor_data(self, player, enemies):
        """現在のフロアを表示する"""
        grid = self.get_map()

        print(f"\n--- FLOOR {self.current_floor} (Goal: ★) ---")

        # スタート地点はマップ外。B5の真上にPを表示する。
        if player.pos == self.start_pos and self.start_pos == [0, -1]:
            # print(f"{BRIGHT_RED}[ P ]{RESET}")
            print(f"{WHITE}[ P ]{RESET}")
        else:
            print("      ")

        for y, row in enumerate(grid):
            row_str = "│"

            for x, cell in enumerate(row):

                color = COLOR_MAP.get(
                    cell["card_color"], WHITE
                )
                card_text = (
                    f'{cell["card_color"]}{cell["card_num"]}'
                )

                if player.pos == [x, y]:
                    # disp = f"{BRIGHT_RED}[ P ]{RESET}"
                    # disp = f"{WHITE}P{RESET}"
                    disp = f"{color}{card_text}{RESET}_{WHITE}P{RESET}"

                elif any(enemy.pos == [x, y] for enemy in enemies):
                    # 該当のenemyの検索と、next_posの取得
                    enemy = next(enemy for enemy in enemies if enemy.pos == [x, y])
                    next_pos = enemy.next_pos
                    next_move = [next_pos[0] - x, next_pos[1] - y]
                    if next_move == [1, 0]:     # 右
                        next_move_arrow = "→"
                    elif next_move == [-1, 0]:  # 左
                        next_move_arrow = "←"
                    elif next_move == [0, 1]:   # 下
                        next_move_arrow = "↓"
                    elif next_move == [0, -1]:  # 上
                        next_move_arrow = "↑"

                    # 表示
                    # disp = f"{MAGENTA}EN{RESET}{next_pos}_{next_move_arrow}"
                    disp = f"{MAGENTA}EN{RESET}_{next_move_arrow}"
                    # disp = f"{next_move_arrow}_{MAGENTA}EN{RESET}"

                elif [x, y] == self.goal_pos:
                    disp = f"{color}GOAL{RESET}"  # GOAL表示
                    # disp = f"{color}{card_text}{RESET}_{WHITE}G{RESET}"  # 座標とG

                elif "item" in cell:
                    disp = f"{color}{card_text}{RESET}_{CYAN}I{RESET}"

                elif cell["card_color"] is None:
                    disp = f"{GRAY}_{RESET}"

                else:
                    disp = f" {color}{card_text}{RESET} "

                row_str += f" {disp} │"

            print("┼" + "──────┼" * len(row))
            print(row_str)

        print("┼" + "──────┼" * len(row))
        print("------------------------------------------")

    def show_player_data(self, player, item_manager):
        card_data = player.player_card
        color_code = COLOR_MAP.get(
            card_data["card_color"], WHITE
        )

        card_text = (
            f'{color_code}{card_data["card_color"]}'
            f'{card_data["card_num"]}{RESET}'
        )

        item_text = "なし"

        if item_manager.have_item and item_manager.item_card:
            item = item_manager.item_card
            item_code = COLOR_MAP.get(
                item["card_color"], WHITE
            )

            item_text = (
                f'{item_code}{item["card_color"]}'
                f'{item["card_num"]}{RESET}'
            )

        # print(
        #     f"手札: {card_text} | "
        #     f"所持アイテム: {item_text} | "
        #     f"手数: {player.count_order} | "
        #     f"LIFE: {'♥ ' * player.hp}"
        # )

        print(
            f"LIFE: {'♥ ' * player.hp}| "
            f"手札: {card_text}\n"
            f"座標: x = {player.pos[1]}, y = {player.pos[0]}\n"

            f"所持アイテム: {item_text}\n"
            f"手数: {player.count_order}\n"
        )


class Item:
    def __init__(self):
        self.have_item = False
        self.item_card = None

    def stock_item(self, item_card):
        self.have_item = True
        self.item_card = dict(item_card)

        color_code = COLOR_MAP.get(
            item_card["card_color"], WHITE
        )
        item_text = (
            f'{color_code}{item_card["card_color"]}'
            f'{item_card["card_num"]}{RESET}'
        )

        print(f"\n★ アイテム [{item_text}] を獲得しました。[I]で使用できます")

    def use_item(self, player):
        if not self.have_item or not self.item_card:
            print("\n>> 所持アイテムがありません。")
            return False

        player.update_player_card(
            self.item_card["card_color"],
            self.item_card["card_num"]
        )

        print("\n>> アイテムを使用しました。手札を変更しました。")

        self.reset()
        return True

    def reset(self):
        """アイテムを初期化する"""
        self.have_item = False
        self.item_card = None


# ==========================================
# GAME LOGIC
# ==========================================

def can_move(player_card, target_cell):
    """手札の色または数字が一致すれば移動可能"""

    return (
        player_card["card_color"] == target_cell["card_color"]
        or player_card["card_num"] == target_cell["card_num"]
    )


def check_can_move_somewhere(player, dungeon, enemies):
    """上下左右に移動可能なマスがあるか確認する"""

    x, y = player.pos
    grid = dungeon.get_map()

    height = len(grid)
    width = len(grid[0])

    directions = [
        (0, -1),
        (0, 1),
        (-1, 0),
        (1, 0)
    ]

    for dx, dy in directions:
        nx = x + dx
        ny = y + dy

        if 0 <= nx < width and 0 <= ny < height:

            if any(enemy.pos == [nx, ny] for enemy in enemies):
                continue

            if can_move(player.player_card, grid[ny][nx]):
                return True

    return False


def reset_to_start(player, dungeon, item_manager, enemies):
    """現在のフロアだけを初期化する"""

    # 現在のフロアのマップを初期化
    dungeon.reset_current_floor()

    # プレイヤーの位置を初期化
    player.pos = list(dungeon.start_pos)

    # 手札を初期化
    player.update_player_card(
        dungeon.initial_hand["card_color"],
        dungeon.initial_hand["card_num"]
    )

    # アイテムを初期化
    item_manager.reset()

    # 現在のフロアの敵を再配置
    enemies[:] = init_enemies(dungeon)


# def init_enemies(dungeon):
#     """現在のフロアの敵を生成する"""

#     enemies = []

#     enemy_positions = dungeon.floor_data[
#         dungeon.current_floor - 1
#     ]["enemy_positions"]

#     for x, y in enemy_positions:
#         enemies.append(Enemy(x, y))

#     return enemies

def init_enemies(dungeon):
    """現在のフロアの敵を生成する"""
    enemies = []
    floor = dungeon.floor_data[dungeon.current_floor - 1]
    enemy_ranges = floor["enemy_range"]
    enemy_lengths = floor["enemy_length"]

    # None前提に変えるから、これいらん
    # if floor["enemy_positions"] is None:
    #     raise ValueError("enemy_positions が None 指定で入ったまま")
    
    if floor["enemy_positions"] is None:
        floor["enemy_positions"] = []
    
    if enemy_ranges is None and enemy_lengths is None:
        for x, y in floor["enemy_positions"]:
            enemies.append(Enemy(x, y, [[x, y]]))
        return enemies

    if enemy_ranges is None or enemy_lengths is None:
        raise ValueError("enemy_range と enemy_length は両方設定して")

    if len(enemy_ranges) != len(enemy_lengths):
        raise ValueError("enemy_range と enemy_length の件数が一致しない")

    for enemy_range, enemy_length in zip(enemy_ranges, enemy_lengths):
        if enemy_length > len(enemy_range):
            raise ValueError("enemy_length が enemy_range の座標数を超えてる")

        for x, y in enemy_range[:enemy_length]:
            enemies.append(Enemy(x, y, enemy_range))

    return enemies


# ==========================================
# MAIN GAME LOOP
# ==========================================

def gameloop():

    dungeon = Dungeon()
    item_manager = Item()

    player = Player(*dungeon.start_pos)
    # # enemyの初期化
    # # forで、length分の構成要素と同クラス化、これをlistとして一括更新対応に
    # enemies = []
    # # enemyの設定情報は、floors:dict内に"enemy_range"と"enemy_length"を保持
    # # len(length)とlengthで二重for、各区にクラス適用で座標
    # for i in range(len(dungeon.floor_data["enemy_length"])):
    #     i_enemy_length = dungeon.floor_data["enemy_length"][i]
    #     i_enemy_range = dungeon.floor_data["enemy_range"][i]
    #     for j in range(i_enemy_length):
    #         enemies.append(Enemy(i_enemy_range[j][0], i_enemy_range[j][1], i_enemy_range))
    # 以後の更新は、スライスまたは座標のリスト番地移動で対応
    enemies = init_enemies(dungeon)

    player.update_player_card(
        dungeon.initial_hand["card_color"],
        dungeon.initial_hand["card_num"]
    )

    # enemies = init_enemies(dungeon)

    game_active = True
    result = "ゲームオーバー"

    show_game_rule()

    while game_active and player.hp > 0:

        dungeon.show_floor_data(player, enemies)
        dungeon.show_player_data(player, item_manager)

        # 移動可能なマスがない場合
        if not check_can_move_somewhere(
            player, dungeon, enemies
        ):

            print("\n【ダメージ】移動できるマスがありません")

            player.hp_update()

            if player.hp <= 0:
                break

            print(">> 現在のフロアを初期化します。")

            reset_to_start(
                player, dungeon, item_manager, enemies
            )

            continue

        cmd = input(
            "選択 (W/A/S/D:移動 | I:アイテム | Q:終了): "
        ).strip().upper()

        # ゲーム終了
        if cmd == "Q":
            result = "中断"
            game_active = False
            break

        # アイテム使用
        if cmd == "I":
            item_manager.use_item(player)
            continue

        directions = {
            "W": (0, -1),
            "A": (-1, 0),
            "S": (0, 1),
            "D": (1, 0)
        }

        if cmd not in directions:
            print(">> W / A / S / D / I / Q を入力してください。")
            continue

        dx, dy = directions[cmd]

        nx = player.pos[0] + dx
        ny = player.pos[1] + dy

        grid = dungeon.get_map()

        # マップ外への移動を確認
        if not (
            0 <= nx < len(grid[0])
            and 0 <= ny < len(grid)
        ):
            print(">> マップの外には移動できません。")
            continue

        # 敵との接触を確認
        if any(enemy.pos == [nx, ny] for enemy in enemies):

            print("\n【ダメージ】敵と接触しました！")

            player.hp_update()

            if player.hp <= 0:
                break

            print(">> 現在のフロアを初期化します。")

            reset_to_start(
                player, dungeon, item_manager, enemies
            )

            continue

        target_cell = grid[ny][nx]

        # カードの色・数字を確認
        if not can_move(player.player_card, target_cell):
            print(">> 手札の色または数字が一致しません。")
            continue

        # 移動先のカードと手札を交換
        old_hand = dict(player.player_card)
        new_hand = dict(target_cell)

        new_hand.pop("item", None)

        # アイテムを取得
        if "item" in target_cell:
            item_card = target_cell.pop("item")
            item_manager.stock_item(item_card)

        player.update_player_card(
            new_hand["card_color"],
            new_hand["card_num"]
        )

        dungeon.update_cell_card(
            nx, ny, old_hand
        )

        player.pos = [nx, ny]
        player.count_order += 1

        # ----------------------------------
        # フロアクリア判定
        # ----------------------------------
        if player.pos == dungeon.goal_pos:

            dungeon.show_floor_data(player, enemies)

            print(f"\n★ {dungeon.current_floor}層目をクリアしました！")

            # 最終フロアか確認
            if dungeon.current_floor == len(dungeon.floor_data):

                result = "クリア"
                print("\n★★★ 全フロアクリア！おめでとう！ ★★★")

                game_active = False

            else:
                # 次のフロアへ進む
                dungeon.next_floor()

                print(
                    f"\n次は {dungeon.current_floor}層目です！"
                )

                # プレイヤーを次のフロアの初期状態にする
                player.pos = list(dungeon.start_pos)

                player.update_player_card(
                    dungeon.initial_hand["card_color"],
                    dungeon.initial_hand["card_num"]
                )

                # アイテムを初期化
                item_manager.reset()

                # 敵を次のフロア用に変更
                enemies = init_enemies(dungeon)

                print("次のフロアを開始します！")

        else:
            for enemy in enemies:
                enemy.update_enemy_pos()

            if any(enemy.pos == player.pos for enemy in enemies):
                print("\n【ダメージ】移動する敵と接触しました！")
                player.hp_update()

                if player.hp <= 0:
                    break

                print(">> 現在のフロアを初期化します。")
                reset_to_start(
                    player, dungeon, item_manager, enemies
                )

    show_result(
        player,
        dungeon.current_floor,
        result
    )


if __name__ == "__main__":
    gameloop()