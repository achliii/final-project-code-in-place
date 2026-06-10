from ai import call_gpt

def main():
    # choose your language
    print('\n╔══════════════════════════════════════════╗')
    print('║             LANGUAGE SELECT              ║')
    print('╚══════════════════════════════════════════╝')
    print('\n1. English')
    print('2. Español')
    lang_choice = input('\nChoose your language (1 or 2): ').strip()

    # questions in language selected
    if lang_choice == '1':
        title = "          HEMOGRAM DIAGNOSTICIAN          "
        lbl_hemo = "Enter your hemoglobin: "
        lbl_rdw = "Enter your RDW%: "
        lbl_vcm = "Enter your VCM: "
        lbl_hcm = "Enter your HCM: "
        loading = "\nLoading diagnosis...\n"
    else:
        # spanish is selected for default
        title = "       DIAGNOSTICADOR DE HEMOGRAMAS       "
        lbl_hemo = "Ingrese su hemoglobina: "
        lbl_rdw = "Ingrese su RDW%: "
        lbl_vcm = "Ingrese su VCM: "
        lbl_hcm = "Ingrese su HCM: "
        loading = "\nCargando diagnóstico...\n"
    
    print('\n╔══════════════════════════════════════════╗')
    print(f'║{title}║')
    print('╚══════════════════════════════════════════╝')
    hemoglobina = input(f'\n{lbl_hemo}')
    rdw = input(lbl_rdw)
    vcm = input(lbl_vcm)
    hcm = input(lbl_hcm)

    print(loading)

    # build prompt with inputs
    if lang_choice == '1':
        prompt = f'''Tell me what type of anemia it is, based on these values:\n
                    hemoglobin: {hemoglobina}\n
                    rdw%: {rdw}\n
                    mcv: {vcm}\n
                    mch: {hcm}
                    also, provide recommendations for improvement\n
                    the response must be summarized'''
    else:
        prompt = f"""dime qué tipo de anemia es, según estos valores:\n
                    hemoglobina: {hemoglobina}\n
                    rdw%: {rdw}\n
                    vcm: {vcm}\n
                    hcm: {hcm}\n
                    también, da recomendaciones para mejora\n
                    la respuesta debe de ser resumida"""

    result = call_gpt(prompt)
    print(result)

if __name__ == "__main__":
    main()