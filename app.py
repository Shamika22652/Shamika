import streamlit as st
import requests
from bs4 import BeautifulSoup
import pandas as pd
import validators

st.set_page_config(page_title="Interactive Web Scraper", page_icon="🌐", layout="wide")

st.title("🌐 Interactive Web Scraper")
st.write("Enter any website URL to fetch basic data like links and headings.")

url = st.text_input("Enter website URL (e.g. https://example.com):")

if st.button("Scrape Website"):
    if not validators.url(url):
        st.error("❌ Please enter a valid URL starting with http or https.")
    else:
        try:
            headers = {"User-Agent": "Mozilla/5.0"}
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "lxml")

            # Extract all links
            links = [a["href"] for a in soup.find_all("a", href=True)]
            headings = [h.get_text(strip=True) for h in soup.find_all(["h1", "h2", "h3"])]

            st.subheader("🔗 Extracted Links")
            st.dataframe(pd.DataFrame(links, columns=["Links"]).head(20))

            st.subheader("📰 Extracted Headings")
            st.dataframe(pd.DataFrame(headings, columns=["Headings"]).head(20))

            # Option to download
            df_links = pd.DataFrame(links, columns=["Links"])
            df_headings = pd.DataFrame(headings, columns=["Headings"])
            combined = pd.concat([df_links, df_headings], axis=1)
            
            csv = combined.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="⬇️ Download Data as CSV",
                data=csv,
                file_name="scraped_data.csv",
                mime="text/csv"
            )

        except requests.exceptions.RequestException as e:
            st.error(f"⚠️ Request failed: {e}")
        except Exception as e:
            st.error(f"⚠️ Something went wrong: {e}")
