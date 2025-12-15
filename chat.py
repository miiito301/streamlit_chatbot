import streamlit as st
from chat_ruby import Rubify
from chat_eliza import Doctor
from chat_translation import Translator

def on_select():
    del st.session_state["transactions"] #サービス選択肢を変更するたび会話履歴がリセットされる


if  'ルビ振り' not in st.session_state: #session_stateは辞書のようなもので、存在しないキーにアクセスするとエラーになる
    st.session_state["ルビ振り"]=Rubify() # ルビ振りキーにルビ振りクラスのオブジェクトをセット


if 'セラピー' not in st.session_state:
    st.session_state["セラピー"]=Doctor()


if '日英翻訳' not in st.session_state:
    st.session_state["日英翻訳"]=Translator()


if 'transactions' not in st.session_state:
    st.session_state["transactions"]=[] #空のリストをtransactionsにセット。ユーザーとボットの入力を保存するため


options=["ルビ振り","セラピー","日英翻訳"]

with st.sidebar:
    st.header('チャットサービス')
    selected=st.selectbox(
        label="サービスを選んでください",
        options=options,
        index=0, #未選択時のデフォルト値
        on_change=on_select #ユーザー操作がおこなわれた時に呼び出されるイベントコールバック関数
    )


chat=st.session_state[selected] #chatに選択されたサービスをセット
st.html(f"> {chat.initial()}") #各クラスのinitialめっそどが起動


text=st.chat_input(placeholder="にゅうりょくしろー") #チャットテキストの入力フィールドを配置
if text:
    response=chat.respond(text) #各クラスのrespondメソッド起動
    st.session_state.transactions.append(text) #ユーザーの入力を保存
    st.session_state.transactions.append(f">{response}") #ボットの入力を保存


#保存された会話を表示
for show in st.session_state["transactions"]:
    st.html(show)