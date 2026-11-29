import streamlit as st
from views.patient import retrieve_patient, create_patient, update_patient, delete_patient

PATIENT_ACTIONS = [
    "🔍 Abrufen (GET)",
    "➕ Erstellen (POST)",
    "✏️ Aktualisieren (PUT)",
    "🗑️ Löschen (DELETE)",
]

def _set_patient_action(action: str):
    st.session_state.patient_action = action

def render(patient_api):
    if "patient_action" not in st.session_state:
        st.session_state.patient_action = PATIENT_ACTIONS[0]

    # --- Festes Aktionsmenü innerhalb der Ressource Patient ---
    st.markdown("### 👤 Patient (CRUD)")
    action_cols = st.columns(len(PATIENT_ACTIONS))
    for col, action in zip(action_cols, PATIENT_ACTIONS):
        is_active = st.session_state.patient_action == action
        with col:
            st.button(
                action,
                key=f"patient_nav_{action}",
                use_container_width=True,
                type="primary" if is_active else "secondary",
                on_click=_set_patient_action,
                args=(action,),
            )

    st.divider()

    # --- Scrollbarer Arbeitsbereich darunter ---
    current_action = st.session_state.patient_action
    with st.container(height=550, border=False):
        if current_action == PATIENT_ACTIONS[0]:
            retrieve_patient.render(patient_api)
        elif current_action == PATIENT_ACTIONS[1]:
            create_patient.render(patient_api)
        elif current_action == PATIENT_ACTIONS[2]:
            update_patient.render(patient_api)
        elif current_action == PATIENT_ACTIONS[3]:
            delete_patient.render(patient_api)