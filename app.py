import streamlit as st
from chatbot import get_response

st.set_page_config(
    page_title="Multi-Expert AI Chatbot",
    page_icon="🤖",
    layout="centered",

)

st.title("🤖 Multi-Expert AI Chatbot")
st.caption("Programming | Math | General Knowledge")

if "messages" not in st.session_state:
    st.session_state.messages=[]

with st.sidebar:
    st.header("Chat settings")

    if st.button("Clear Chat"):
        st.session_state.messages=[]    
        st.rerun()


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if message["role"]=="user":
          st.markdown(message["content"])

        else:
            st.markdown(message["content"])

            st.divider()
            st.markdown("**Summary:**")
            st.write(message["summary"])

            st.markdown(
                f"**Category:** {message['category']}"
                )
            st.markdown(
                        f"**confidence:** {message['confidence']}"
                    )
            st.markdown("**Keywords:**")
            st.write("".join(message["keywords"]))

question = st.chat_input("Ask a question")

if question:

    st.session_state.messages.append(
        {"role":"user",
        "content":question
        })

    with st.chat_message("user"):
         st.markdown(question)

    with st.chat_message("assistant"):
              
            with st.spinner("Thinking..."):

                try:
                        response = get_response(question)
                        st.markdown(response.answer)
                        st.divider()
                        st.markdown("**Summary:**")
                        st.write(response.summary)
                        st.markdown(
                            f"**Category:** {response.category}"
                            )
                        st.markdown(
                            f"**Confidence:** {response.confidence}"
                        )

                        st.markdown("**Keywords:**")
                        st.write(",".join(response.keywords))

                        st.session_state.messages.append(
                            {
                                "role":"assistant",
                                "content":response.answer,
                                "summary":response.summary,
                                "category":response.category,
                                "confidence":response.confidence,
                                "keywords":response.keywords
                            }
                        )   

                except Exception as e:
                     st.error(f"Something went wrong: {e}")
