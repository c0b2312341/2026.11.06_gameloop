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