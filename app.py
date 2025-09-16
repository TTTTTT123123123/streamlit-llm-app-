import os
from dotenv import load_dotenv
import streamlit as st

# 環境変数を読み込む
load_dotenv()

# LangChainの必要なモジュールをインポート
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema import SystemMessage, HumanMessage

# APIキーを環境変数から取得
openai_api_key = os.getenv("OPENAI_API_KEY")
if not openai_api_key:
    st.error("OPENAI_API_KEY が設定されていません。環境変数または .env ファイルを確認してください。")
    st.stop()

# LLMを呼び出す関数
def get_llm_response(input_text, expert_type):
    # ChatOpenAIのインスタンスを作成
    chat = ChatOpenAI(model="gpt-3.5-turbo", temperature=0, openai_api_key=openai_api_key)

    # 専門家に応じてシステムメッセージを分岐
    if expert_type == "料理の専門家：材料を入力すると最高のレシピを提案します。":
        system_message = SystemMessage(content="あなたはプロの料理人です。与えられた食材に基づいて、最高のレシピを提案してください。食用に適さない食材や、健康に害を及ぼす可能性のある組み合わせは避けてください。")
    elif expert_type == "旅行の専門家：目的地と予算を入力すると最適な旅行プランを提案します。":
        system_message = SystemMessage(content="あなたは旅行プランナーです。目的地と予算に基づいて、最適な旅行プランを提案してください。現実に存在しない場所や非現実的なプランは提案しないでください。")
    else:
        # どの条件にも当てはまらなかった場合のデフォルトのメッセージ
        system_message = SystemMessage(content="あなたは、ユーザーが選択した専門家として回答します。...")
   
    # ユーザーからのメッセージを作成
    human_message = HumanMessage(content=input_text)
   
    # プロンプトテンプレートを作成
    prompt = ChatPromptTemplate.from_messages([system_message, human_message])

    # LLMを呼び出して回答を取得
    response = chat.invoke(prompt.format_messages(input_text=input_text))
    return response.content

st.write("### アプリの概要と使い方")
st.write("このアプリは、選んだ専門家が質問に答えてくれます。")
st.write("1. 動作モードから専門家を選択します。")
st.write("2. 質問したい内容を入力フォームに入力します。")
st.write("3. 「実行」ボタンを押すと、専門家からの回答が表示されます。")

st.divider()

# ラジオボタンで専門家を選択
expert_mode = st.radio(
    "動作モードを選択してください。",
    ["料理の専門家：材料を入力すると最高のレシピを提案します。", "旅行の専門家：目的地と予算を入力すると最適な旅行プランを提案します。"]
)

# 区切り線（水平線）を表示する
st.divider()

if expert_mode == "料理の専門家：材料を入力すると最高のレシピを提案します。":
    input_label = "材料を入力してください。"
elif expert_mode == "旅行の専門家：目的地と予算を入力すると最適な旅行プランを提案します。":
    input_label = "目的地と予算を入力してください。"

# 入力フォーム
user_input = st.text_input(label=input_label)

# 実行ボタンが押されたときの処理
if st.button("実行"):
    if user_input:
        # LLMを呼び出す関数を実行
        with st.spinner("専門家が回答を考えています..."):
            response_text = get_llm_response(user_input, expert_mode)
       
        # 回答を表示
        st.divider()
        st.write("#### 回答")
        st.write(response_text)
    #入力せずに実行を押した場合   
    else:
        st.error("質問内容を入力してください。")