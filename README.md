◼︎格納先
/Users/xxx/economic_indicators_csv

◼︎実行コマンド
python3 economic_indicators_csv.py


ーーー以下プログラム仕様ーーー

◼︎使用プログラム言語
Python

◼︎処理概要
　スクレイピングを行い、結果をCSVファイルに出力する。

◼︎出力イメージ
　ヘッダ項目は、「日付（曜日）」「時間」「指標名」「前回ドル円変動幅」「前回（改定）」「予想」「結果」とする。

◼︎処理手順の流れ
①コンソールに日付を入力するよう指示する。
　例）2025-01-01
　　　2025-01-08
　　　2025-01-15
　エンターを押すと、②処理を開始。コンソールに開始メッセージを出力。

②①で入力した値をURLの末尾に付与して検索する。
　URL）https://fx.minkabu.jp/indicators?date=
　入力イメージ）2025-01-01・・・https://fx.minkabu.jp/indicators?date=2025-01-01 に遷移する。
　　　　　　　　2025-01-08・・・https://fx.minkabu.jp/indicators?date=2025-01-08 に遷移する。
　　　　　　　　2025-01-15・・・https://fx.minkabu.jp/indicators?date=2025-01-15 に遷移する。

③以下の情報をスクレイピングする。
　table class="tbl-border tbl-fixed tbl-alternate mt5 mb5"の中の、
　caption class="tbl__caption tlft pl10 pt5 pb5 fs-s fbd"の値を取得する。
　③-1.取得した値を、「日付（曜日）」に代入する。

④table1つごとに、以下の情報をスクレイピングする。
　class="eilist__time p5 tbl__time-old"は<span>の値を取得する。
　④-1.取得した値を、「時間」に代入する。
　class="tbl__middle eilist__time p5"は取得しない。
　class="tbl__middle p5"は<p class="flexbox__grow fbd">の値を取得する。
　④-2.取得した値を、「指標名」に代入する。
　class="tbl__middle eilist__star p5"は取得しない。
　class="tbl__middle eilist__move trit pt5 pr5"は<span>の値を取得する。
　④-3.取得した値を、「前回ドル円変動幅」に代入する。
　class="tbl__middle eilist__data trit pt5 pr5"は<span>の値を取得する。
　④-4.取得した値を、「前回（改定）」に代入する。
　class="tbl__middle eilist__data trit pt5 pr5"は<span>の値を取得する。
　④-5.取得した値を、「予想」に代入する。
　class="tbl__middle eilist__data trit pt5 pr5"は<span>の値を取得する。
　④-6.取得した値を、「結果」に代入する。

⑤③へ戻り次のtable class="tbl-border tbl-fixed tbl-alternate mt5 mb5"に移動する。

⑥⑤で取得できない場合は処理を終了し、コンソールに完了メッセージを出力。
　その後、作成したCSVファイルを直下のディレクトリに出力する。


