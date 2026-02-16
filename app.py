import streamlit as st
import speech_recognition as sr
import datetime

# Configuration for the page
st.set_page_config(page_title="Myanmar Voice To Text", page_icon="🇲🇲", layout="centered")

# Initialize session state for history and current text
if 'history' not in st.session_state:
    st.session_state.history = []
if 'current_text' not in st.session_state:
    st.session_state.current_text = ""

def main():
    st.title("🎤 Myanmar Voice to Text")
    
    # Navigation/Tabs for the 3 main functions
    tab1, tab2, tab3 = st.tabs(["🔴 Record", "💾 Save & Rename", "📂 Check Messages"])

    # --- TAB 1: RECORD ---
    with tab1:
        st.header("Voice Recording")
        st.write("Press the button below and speak in Myanmar accent.")
        
        if st.button("🎤 Start Recording", use_container_width=True):
            recognizer = sr.Recognizer()
            with sr.Microphone() as source:
                st.info("Listening... Please speak now.")
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                try:
                    audio_data = recognizer.listen(source, timeout=10, phrase_time_limit=15)
                    st.success("Audio captured! Transcribing...")
                    
                    # Recognize using Myanmar locale
                    text = recognizer.recognize_google(audio_data, language="my-MM")
                    st.session_state.current_text = text
                    st.text_area("Transcribed Text:", value=text, height=150)
                    
                except sr.UnknownValueError:
                    st.error("Could not understand the audio. Please try again.")
                except Exception as e:
                    st.error(f"Error: {str(e)}")

    # --- TAB 2: SAVE & RENAME ---
    with tab2:
        st.header("Save Transcription")
        if st.session_state.current_text:
            st.write("Current Content:")
            st.info(st.session_state.current_text)
            
            # Input for custom filename
            default_name = f"myanmar_note_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"
            file_name = st.text_input("Rename File:", value=default_name)
            
            if st.button("Confirm Save", use_container_width=True):
                # Add to history
                entry = {
                    "name": f"{file_name}.txt",
                    "content": st.session_state.current_text,
                    "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
                }
                st.session_state.history.append(entry)
                
                # Create download button for .txt (WPS Compatible)
                st.download_button(
                    label="📥 Download .txt for WPS Office",
                    data=st.session_state.current_text,
                    file_name=f"{file_name}.txt",
                    mime="text/plain"
                )
                st.success(f"Saved to history as {file_name}.txt")
        else:
            st.warning("No text recorded yet. Go to the Record tab first.")

    # --- TAB 3: CHECK MESSAGES ---
    with tab3:
        st.header("Saved Messages History")
        if not st.session_state.history:
            st.write("No saved messages found.")
        else:
            for i, item in enumerate(reversed(st.session_state.history)):
                with st.expander(f"📄 {item['name']} ({item['time']})"):
                    st.write(item['content'])
                    st.download_button(
                        label="Download Again",
                        data=item['content'],
                        file_name=item['name'],
                        mime="text/plain",
                        key=f"dl_{i}"
                    )

    # Sidebar Footer
    st.sidebar.markdown("---")
    st.sidebar.write("🇲🇲 **Myanmar Voice Tool**")
    st.sidebar.caption("Supports Burmese Accents via Google ASR")

if __name__ == "__main__":
    main()