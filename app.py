import streamlit as st
import pandas as pd

st.set_page_config(page_title="Ore Convoy - Industrial Suite", page_icon="🚀", layout="wide")

st.title("🚀 Ore Convoy — Industrial & Mining Suite")
st.markdown("Community interactive planner for **Fuel Blocks, Tech II Production, Invention & Ores**.")

tab1, tab2, tab3 = st.tabs([
    "⛽ Fuel Blocks & Planetary",
    "⚙️ Tech II & Invention",
    "⛏️ Ores & Minerals"
])

# ==============================================================================
# TAB 1: FUEL BLOCKS & PLANETARY
# ==============================================================================
with tab1:
    st.header("1. Fuel Block Production Calculator")

    col1, col2, col3 = st.columns(3)
    with col1:
        faction = st.selectbox(
            "Select Fuel Block type:",
            [
                "Nebula Fuel Block (The Directorate - State)",
                "Solar Fuel Block (The Throne - Imperial)",
                "Aether Fuel Block (The Union - Federal)",
                "Primal Fuel Block (The Clans - Republic)"
            ]
        )
    with col2:
        batches = st.number_input("Number of batches to produce (1 batch = 10 Fuel Blocks):", min_value=1, value=10, step=1)
    with col3:
        ice_choice = st.selectbox(
            "Select Ice type to mine:",
            [
                "Faction Ice (High-sec / Patrolled)",
                "Sun Crust (Frontier / Low-sec)",
                "Void Rime (Lawless / Null-sec)"
            ]
        )

    total_fb = batches * 10
    faction_prefix = faction.split()[0]
    isotope_name = faction_prefix + " Isotopes"

    iso_req = batches * 30
    brine_req = batches * 12
    cryo_req = batches * 8
    gel_req = batches * 1
    parts_req = batches * 1

    def calc_raw_ice(y_iso, y_brine, y_cryo):
        return round(max((iso_req / y_iso) * 20, (brine_req / y_brine) * 20, (cryo_req / y_cryo) * 20), 1)

    ice_name_map = {
        "Nebula": "Snow Lacquer (State)",
        "Solar": "Pale Rime (Imperial)",
        "Aether": "Sapphire Floe (Federal)",
        "Primal": "Drift Glacier (Republic)"
    }
    faction_ice_label = ice_name_map[faction_prefix]

    raw_faction = calc_raw_ice(8.7, 5.8, 2.9)
    raw_sun = calc_raw_ice(5.8 if faction_prefix == "Primal" else 11.6, 23.2, 11.6)
    raw_void = calc_raw_ice(14.5, 11.7, 11.7)

    if "Faction" in ice_choice:
        ice_name = faction_ice_label
        raw_ice_needed = raw_faction
    elif "Sun Crust" in ice_choice:
        ice_name = "Sun Crust (Frontier)"
        raw_ice_needed = raw_sun
    else:
        ice_name = "Void Rime (Lawless)"
        raw_ice_needed = raw_void

    st.subheader(f"📦 Materials needed for **{total_fb} {faction.split(' (')[0]}**")

    m1, m2, m3, m4, m5 = st.columns(5)
    m1.metric(isotope_name, f"{iso_req}")
    m2.metric("Deep Brine", f"{brine_req}")
    m3.metric("Cryoflux", f"{cryo_req}")
    m4.metric("Thermal Gel (P2)", f"{gel_req}")
    m5.metric("Machine Parts (P2)", f"{parts_req}")

    st.info(f"⛏️ **Recommended Ice:** **{ice_name}** — Mine approx. **{raw_ice_needed} raw units** to cover all isotopes and reagents.")

    st.subheader("📊 Raw Ice Units Needed Comparison (Lower = Faster Mining)")
    df_ice_chart = pd.DataFrame({
        "Ice Source": [faction_ice_label, "Sun Crust (Frontier)", "Void Rime (Lawless)"],
        "Raw Units Needed": [raw_faction, raw_sun, raw_void]
    }).set_index("Ice Source")
    st.bar_chart(df_ice_chart, color="#00d4ff")

    st.divider()
    st.header("2. Ice Refining Yield Table (per 20 units)")
    df_ice = pd.DataFrame([
        {"Ice Type": "Pale Rime", "Space": "Imperial (Patrolled)", "Isotopes": "8.7 Solar", "Deep Brine": 5.8, "Cryoflux": 2.9, "Extra": "-"},
        {"Ice Type": "Snow Lacquer", "Space": "State / Directorate (Patrolled)", "Isotopes": "8.7 Nebula", "Deep Brine": 5.8, "Cryoflux": 2.9, "Extra": "-"},
        {"Ice Type": "Sapphire Floe", "Space": "Federal (Patrolled)", "Isotopes": "8.7 Aether", "Deep Brine": 5.8, "Cryoflux": 2.9, "Extra": "-"},
        {"Ice Type": "Drift Glacier", "Space": "Republic (Patrolled)", "Isotopes": "8.7 Primal", "Deep Brine": 5.8, "Cryoflux": 2.9, "Extra": "-"},
        {"Ice Type": "Sun Crust", "Space": "Frontier (Low-sec)", "Isotopes": "11.6 Solar/Nebula/Aether + 5.8 Primal", "Deep Brine": 23.2, "Cryoflux": 11.6, "Extra": "-"},
        {"Ice Type": "Void Rime", "Space": "Lawless (Null-sec)", "Isotopes": "14.5 of ALL 4 isotopes", "Deep Brine": 11.7, "Cryoflux": 11.7, "Extra": "11.6 Bastion Clathrates"},
    ])
    st.dataframe(df_ice, use_container_width=True, hide_index=True)

    st.divider()
    st.header("3. Planetary Industry Chains (Optimal 3-Planet Setup)")
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("🧪 Thermal Gel (4 units/hour)")
        st.markdown("""
        * **Planet 1 (Ice or Oceanic):** Extract **4,800 Drift Plankton** → *Basic Facility* → **30 Green Mass**
        * **Planet 2 (Gas, Ice, Oceanic, Storm, Temperate):** Extract **4,800 Brine Pools** → *Basic Facility* → **30 Clean Water**
        * **Assembly:** **30 Green Mass + 30 Clean Water** in *Advanced Manufacturing Facility* = **4 Thermal Gel/hr**
        * 💡 *Pro Tip:* On an **Oceanic or Ice** planet you can extract both and produce Thermal Gel on **1 single planet**!
        """)
    with c2:
        st.subheader("⚙️ Machine Parts (4 units/hour)")
        st.markdown("""
        * **Planet 2 (Barren, Gas, Storm, Temperate):** Extract **4,800 Carbon Silt** → *Basic Facility* → **30 Biofuel**
        * **Planet 3 (Lava or Plasma):** Extract **4,800 Lattice Crystals** → *Basic Facility* → **30 Twisted Lattices**
        * **Assembly:** **30 Biofuel + 30 Twisted Lattices** in *Advanced Manufacturing Facility* = **4 Machine Parts/hr**
        """)

    st.success("📌 **Production Note:** No BPO required! Fuel Blocks are crafted directly in the **Industry** tab of any station and burn **2 blocks/hour per active service** (any Fuel Block faction type works).")
    # ==============================================================================
# TAB 2: TECH II PRODUCTION & INVENTION
# ==============================================================================
with tab2:
    st.header("⚙️ Tech II Material & Component Calculator")
    st.markdown("""
    **Tech II Production Chain:**
    1. Mine **moon ore** and refine it into *moon materials*.
    2. React moon materials into **advanced materials** (*Ice, gas & moons* tab).
    3. Build **Tech II components** from advanced materials (requires **Fabrication IV / Industry IV**).
    4. Invent a **Tech II BPC** from a Tech I BPC using **Datacores** + optional **Decryptor Keys**.
    5. Build the Tech II item/hull using its Tech I materials + Tech II components.
    """)

    t2_recipes = {
        "Umbrium Carbide Armor Plate": {"out": 2, "mats": {"Umbrium Carbide": 1, "Embrium Carbide": 1}, "skill": "Fabrication IV"},
        "Pulse Reactor Unit": {"out": 2, "mats": {"Glacium Carbonide": 1, "Solium Carbide": 1}, "skill": "Fabrication IV"},
        "Pulse Thruster": {"out": 2, "mats": {"Lattice Fibers": 1, "Solium Carbide": 1}, "skill": "Fabrication IV"},
        "Lattice Microprocessor": {"out": 1, "mats": {"Quantum Transistors": 1, "Glacium Carbonide": 1, "Cold Conductors": 1}, "skill": "Fabrication IV"},
        "Survey Sensor Cluster": {"out": 1, "mats": {"Magnagel": 2, "Resin Composites": 1}, "skill": "Fabrication IV"},
    }

    t2_col1, t2_col2 = st.columns([2, 1])
    with t2_col1:
        selected_t2 = st.selectbox("Select Tech II Component:", list(t2_recipes.keys()))
    with t2_col2:
        t2_runs = st.number_input("Number of production runs:", min_value=1, value=5, step=1)

    recipe_info = t2_recipes[selected_t2]
    total_t2_out = recipe_info["out"] * t2_runs

    st.subheader(f"📦 Required Advanced Materials for **{total_t2_out}x {selected_t2}** ({t2_runs} runs)")
    cols_t2 = st.columns(len(recipe_info["mats"]))
    for idx, (mat_name, qty_per_run) in enumerate(recipe_info["mats"].items()):
        cols_t2[idx].metric(mat_name, f"{qty_per_run * t2_runs}")

    st.divider()
    st.subheader("📋 All Tech II Components Reference")
    df_t2 = pd.DataFrame([
        {"Component": "Umbrium Carbide Armor Plate", "Output/Run": 2, "Advanced Materials Needed": "1x Umbrium Carbide + 1x Embrium Carbide", "Skill": "Fabrication IV"},
        {"Component": "Pulse Reactor Unit", "Output/Run": 2, "Advanced Materials Needed": "1x Glacium Carbonide + 1x Solium Carbide", "Skill": "Fabrication IV"},
        {"Component": "Pulse Thruster", "Output/Run": 2, "Advanced Materials Needed": "1x Lattice Fibers + 1x Solium Carbide", "Skill": "Fabrication IV"},
        {"Component": "Lattice Microprocessor", "Output/Run": 1, "Advanced Materials Needed": "1x Quantum Transistors + 1x Glacium Carbonide + 1x Cold Conductors", "Skill": "Fabrication IV"},
        {"Component": "Survey Sensor Cluster", "Output/Run": 1, "Advanced Materials Needed": "2x Magnagel + 1x Resin Composites", "Skill": "Fabrication IV"},
    ])
    st.dataframe(df_t2, use_container_width=True, hide_index=True)

    st.divider()
    st.header("🔬 Tech II Invention: Datacores & Decryptors")
    st.info("💡 **Invention Rule:** Requires a **Tech I Blueprint Copy (BPC)**, Encryption Methods, a Research Lab, and **2 kinds of Datacores** (2 of each for items, more for hulls). *Ships invent from hull + mechanical datacores; drones from electronic + nanite; items by type.*")

    inv_c1, inv_c2 = st.columns(2)
    with inv_c1:
        st.subheader("🧬 Datacores & Required Skills")
        df_datacores = pd.DataFrame([
            {"Datacore": "Research Core: Mechanical Design", "Required Skill": "Hull Design"},
            {"Datacore": "Research Core: Electronic Design", "Required Skill": "Circuit Design"},
            {"Datacore": "Research Core: Propulsion Design", "Required Skill": "Engine Design"},
            {"Datacore": "Research Core: Optics", "Required Skill": "Lens Design"},
            {"Datacore": "Research Core: Nanotech Design", "Required Skill": "Nanoforge Design"},
            {"Datacore": "Research Core: Gravitics", "Required Skill": "Field Design"},
            {"Datacore": "Research Core: Starship Hull Engineering", "Required Skill": "Starship Hull Engineering"},
        ])
        st.dataframe(df_datacores, use_container_width=True, hide_index=True)

    with inv_c2:
        st.subheader("🔑 Decryptor Keys (Optional Modifiers)")
        df_decryptors = pd.DataFrame([
            {"Decryptor Key": "Accelerant Key", "Chance": 1.2, "Runs": 1, "ME": 2, "TE": 10},
            {"Decryptor Key": "Attainment Key", "Chance": 1.8, "Runs": 4, "ME": -1, "TE": 4},
            {"Decryptor Key": "Augmentation Key", "Chance": 0.6, "Runs": 9, "ME": -2, "TE": 2},
            {"Decryptor Key": "Parity Key", "Chance": 1.5, "Runs": 3, "ME": 1, "TE": -2},
            {"Decryptor Key": "Process Key", "Chance": 1.1, "Runs": 0, "ME": 3, "TE": 6},
            {"Decryptor Key": "Symmetry Key", "Chance": 1.0, "Runs": 2, "ME": 1, "TE": 8},
        ])
        st.dataframe(df_decryptors, use_container_width=True, hide_index=True)

    st.subheader("📊 Decryptor Keys Visual Comparison (Chance Multiplier & Bonus Runs)")
    df_dec_chart = df_decryptors.set_index("Decryptor Key")[["Chance", "Runs"]]
    st.bar_chart(df_dec_chart)
    # ==============================================================================
# TAB 3: ORES & MINERALS DATABASE
# ==============================================================================
with tab3:
    st.header("⛏️ Ores & Minerals Refining Guide")
    st.markdown("Base refining yields per **batch of 100 units at 100% yield** (starter station yield is 50%).")

    ores_data = [
        {"Ore": "Carusite", "Tier": "Tier 1", "Security": "8 to 10 (Patrolled)", "m3": 0.12, "Ferrium": 476, "Silvane": 0, "Plexium": 0, "Lumagen": 0, "Novarium": 0, "Verdane": 0, "Auralith": 0, "Xenthium": 0},
        {"Ore": "Lyprosire", "Tier": "Tier 2", "Security": "6 to 7 (Patrolled)", "m3": 0.20, "Ferrium": 555, "Silvane": 250, "Plexium": 0, "Lumagen": 0, "Novarium": 0, "Verdane": 0, "Auralith": 0, "Xenthium": 0},
        {"Ore": "Draekine", "Tier": "Tier 3", "Security": "5 (Patrolled)", "m3": 0.35, "Ferrium": 0, "Silvane": 552, "Plexium": 225, "Lumagen": 0, "Novarium": 0, "Verdane": 0, "Auralith": 0, "Xenthium": 0},
        {"Ore": "Goranite", "Tier": "Tier 4", "Security": "4 (Frontier)", "m3": 0.60, "Ferrium": 1309, "Silvane": 0, "Plexium": 343, "Lumagen": 177, "Novarium": 0, "Verdane": 0, "Auralith": 0, "Xenthium": 0},
        {"Ore": "Sylekspar", "Tier": "Tier 5", "Security": "2 to 3 (Frontier)", "m3": 1.00, "Ferrium": 0, "Silvane": 1029, "Plexium": 0, "Lumagen": 366, "Novarium": 154, "Verdane": 0, "Auralith": 0, "Xenthium": 0},
        {"Ore": "Mavialite", "Tier": "Tier 6", "Security": "1 (Frontier)", "m3": 1.70, "Ferrium": 0, "Silvane": 0, "Plexium": 816, "Lumagen": 0, "Novarium": 327, "Verdane": 147, "Auralith": 0, "Xenthium": 0},
        {"Ore": "Voranite", "Tier": "Tier 7", "Security": "0 (Lawless)", "m3": 2.90, "Ferrium": 2081, "Silvane": 702, "Plexium": 156, "Lumagen": 733, "Novarium": 12, "Verdane": 293, "Auralith": 132, "Xenthium": 0},
        {"Ore": "Qorulite", "Tier": "Tier 8", "Security": "-1 to -3 (Lawless)", "m3": 4.90, "Ferrium": 4389, "Silvane": 1481, "Plexium": 329, "Lumagen": 79, "Novarium": 650, "Verdane": 10, "Auralith": 312, "Xenthium": 106},
        {"Ore": "Velexspar", "Tier": "Tier 9", "Security": "-4 to -6 (Lawless)", "m3": 8.40, "Ferrium": 10538, "Silvane": 3557, "Plexium": 790, "Lumagen": 190, "Novarium": 59, "Verdane": 832, "Auralith": 583, "Xenthium": 288},
        {"Ore": "Qorenine", "Tier": "Tier 10", "Security": "-7 to -10 (Lawless)", "m3": 14.00, "Ferrium": 21684, "Silvane": 7319, "Plexium": 1626, "Lumagen": 488, "Novarium": 146, "Verdane": 49, "Auralith": 776, "Xenthium": 1195},
    ]
    df_ores_raw = pd.DataFrame(ores_data)

    st.subheader("📊 Interactive Mineral Density Chart (Minerals per m³ of Cargo Hold)")
    selected_mineral = st.selectbox(
        "Select a mineral to see which ore fills your cargo hold most efficiently:",
        ["Ferrium", "Silvane", "Plexium", "Lumagen", "Novarium", "Verdane", "Auralith", "Xenthium"]
    )
    df_density = pd.DataFrame({
        "Ore": df_ores_raw["Ore"] + " (" + df_ores_raw["Tier"] + ")",
        f"{selected_mineral} per m³": (df_ores_raw[selected_mineral] / (df_ores_raw["m3"] * 100)).round(2)
    }).set_index("Ore")
    st.bar_chart(df_density, color="#00d4ff")

    st.divider()
    st.subheader("🪨 Ore Families (Tier 1 to Tier 10 — Yields per 100 units)")
    st.dataframe(df_ores_raw, use_container_width=True, hide_index=True)

    st.divider()
    st.subheader("💎 Best Ores per Mineral Summary")
    df_minerals = pd.DataFrame([
        {"Mineral": "Ferrium", "Best Ores (Minerals/m³)": "Carusite (39.7/m³), Lyprosire (27.8/m³), Goranite (21.8/m³)", "Role": "Main building block of every hull and module"},
        {"Mineral": "Silvane", "Best Ores (Minerals/m³)": "Draekine (15.8/m³), Lyprosire (12.5/m³), Sylekspar (10.3/m³)", "Role": "Soft crystal used in nearly all construction"},
        {"Mineral": "Plexium", "Best Ores (Minerals/m³)": "Draekine (6.43/m³), Goranite (5.72/m³), Mavialite (4.8/m³)", "Role": "Flexible alloy for structural parts and electronics"},
        {"Mineral": "Lumagen", "Best Ores (Minerals/m³)": "Sylekspar (3.66/m³), Goranite (2.95/m³), Voranite (2.53/m³)", "Role": "Light-bending powder used in electronics and weapons"},
        {"Mineral": "Novarium", "Best Ores (Minerals/m³)": "Mavialite (1.92/m³), Sylekspar (1.54/m³), Qorulite (1.33/m³)", "Role": "Volatile material that only forms in supernova remnants"},
        {"Mineral": "Verdane", "Best Ores (Minerals/m³)": "Voranite (1.01/m³), Velexspar (0.99/m³), Mavialite (0.86/m³)", "Role": "Rare green crystal for advanced technology"},
        {"Mineral": "Auralith", "Best Ores (Minerals/m³)": "Velexspar (0.69/m³), Qorulite (0.64/m³), Qorenine (0.55/m³)", "Role": "Extremely rare mineral for high-end hulls and weapons"},
        {"Mineral": "Xenthium", "Best Ores (Minerals/m³)": "Qorenine (0.85/m³), Velexspar (0.34/m³), Qorulite (0.22/m³)", "Role": "Rarest mineral, needed for the most advanced equipment"},
    ])
    st.dataframe(df_minerals, use_container_width=True, hide_index=True)



