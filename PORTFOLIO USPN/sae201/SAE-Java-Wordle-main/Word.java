
 
public class Word {
    private String value;
    /**
     * 
     * @param value le constructeur met en minuscule le mot 
     */
    public Word(String value) {
        this.value = value;
        this.value = this.value.toLowerCase();
    }
    /**
     * 
     * @return true si le mot est valide(il respecte les règles), false sinon
     */
    public boolean isValid() {
        if (this.value.length() != 5) {
            return false;
        }
        for (int i = 0; i < this.value.length(); i++) {
            char lettreCourante = this.value.charAt(i);
            if (!Character.isLetter(lettreCourante)) {
                return false;
            }

        }
        for (int i = 0; i < this.value.length(); i++) {
            for (int j = i + 1; j < this.value.length(); j++) {
                if (this.value.charAt(i) == this.value.charAt(j)) {
                    return false;
                }
            }
        }

        return true;
    }
    /**
     * 
     * @param secretWord
     * @return renvoie le tableau en fonction du mot soumis par l'utilisateur
     */
    public LetterStatus[] analyzeAgainst(Word secretWord) {
        LetterStatus[] resultats = new LetterStatus[5];
        String motPropose = this.value.toLowerCase();
        String motSecret = secretWord.value.toLowerCase();

        for (int i = 0; i < 5; i++) {
            char lettreCourante = motPropose.charAt(i);

            if (lettreCourante == motSecret.charAt(i)) {
                resultats[i] = LetterStatus.OK;
            } else if (motSecret.indexOf(lettreCourante) != -1) {
                resultats[i] = LetterStatus.PRESENT;
            } else {
                resultats[i] = LetterStatus.ABSENT;
            }
        }

        return resultats;
    }
    /**
     * 
     * @return retourne la valeur du mot en format texte
     */
    public String getValue() {
        return this.value;
    }
}
