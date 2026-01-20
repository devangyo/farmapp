import streamlit as st

#APP CONFIG
st.set_page_config(page_title="FARMAPP V2", layout="centered")
st.title("FARMAPP V2")


#INPUTS
crop = st.selectbox(
    "Select Crop",
    ["Rice", "Wheat", "Maize", "Cotton", "Pulses"]
)

soil = st.selectbox(
    "Select Soil Type",
    ["Clay", "Loamy", "Sandy"]
)

season = st.selectbox(
    "Select Season",
    ["Kharif", "Rabi", "Zaid"]
)

weather = st.selectbox(
    "Select Weather Condition",
    ["Normal", "Dry", "Heavy Rain", "Humid"]
)

#BUTTON
if st.button("Generate Advisory"):

    #BASE ADVISORY
    advice = f"""
    **Crop:** {crop}  
    **Soil Type:** {soil}  
    **Season:** {season}  
    """

    #IRRIGATION LOGIC
    if soil == "Sandy":
        advice += "**Irrigation:** Frequent light irrigation recommended.\n"
    elif soil == "Clay":
        advice += "**Irrigation:** Moderate irrigation with good drainage.\n"
    else:
        advice += "**Irrigation:** Balanced irrigation schedule.\n"

    #WEATHER ADJUSTMENT 
    if weather == "Heavy Rain":
        advice += " **Weather Alert:** Ensure proper drainage to avoid waterlogging.\n"
    elif weather == "Dry":
        advice += " **Weather Alert:** Increase irrigation frequency to avoid moisture stress.\n"
    elif weather == "Humid":
        advice += " **Weather Alert:** Monitor fungal disease risk.\n"

    #PEST RISK
    pest_map = {
        "Rice": "Brown planthopper, stem borer",
        "Wheat": "Aphids, rust disease",
        "Maize": "Fall armyworm",
        "Cotton": "Bollworms",
        "Pulses": "Pod borers"
    }

    advice += f"**Pest Risk:** {pest_map[crop]}\n"

    #MARKET PRICE ADVISORY
    market_price = {
        "Rice": " Stable demand; favorable prices expected post-harvest.",
        "Wheat": " Prices moderate; avoid distress sale.",
        "Maize": " Rising demand from feed industry.",
        "Cotton": " Strong export demand; hold for better rates.",
        "Pulses": "Price fluctuates; monitor local mandis."
    }

    advice += f"\n**Market Advisory:** {market_price[crop]}"

    #OUTPUT
    st.success("Advisory Generated Successfully")
    st.markdown(advice)
