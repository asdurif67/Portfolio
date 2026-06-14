import org.junit.Test;
import static org.junit.Assert.*;

public class WordTest {

    // ==========================================
    // TESTS POUR LA MÉTHODE isValid()
    // ==========================================

    @Test
    public void testIsValid_MotParfait() {
        Word mot = new Word("table");
        assertTrue("Un mot de 5 lettres sans doublon doit être valide.", mot.isValid());
    }

    @Test
    public void testIsValid_MotTropCourt() {
        Word mot = new Word("chat");
        assertFalse("Un mot de 4 lettres doit être invalide.", mot.isValid());
    }

    @Test
    public void testIsValid_MotTropLong() {
        Word mot = new Word("bateau");
        assertFalse("Un mot de 6 lettres doit être invalide.", mot.isValid());
    }

    @Test
    public void testIsValid_AvecChiffre() {
        Word mot = new Word("mots1");
        assertFalse("Un mot contenant un chiffre doit être invalide.", mot.isValid());
    }

    @Test
    public void testIsValid_AvecDoublon() {
        Word mot = new Word("pomme"); // Contient deux 'M'
        assertFalse("Un mot avec des lettres en double doit être invalide.", mot.isValid());
    }

    // ==========================================
    // TESTS POUR LA MÉTHODE analyzeAgainst()
    // ==========================================

    @Test
    public void testAnalyzeAgainst_VictoireParfaite() {
        Word secret = new Word("plage");
        Word essai = new Word("plage");
        
        LetterStatus[] resultat = essai.analyzeAgainst(secret);
        
        // On vérifie que les 5 lettres sont OK
        for (int i = 0; i < 5; i++) {
            assertEquals("La lettre à l'index " + i + " devrait être OK.", LetterStatus.OK, resultat[i]);
        }
    }

    @Test
    public void testAnalyzeAgainst_ToutFaux() {
        Word secret = new Word("chien");
        Word essai = new Word("loups"); // Aucune lettre en commun
        
        LetterStatus[] resultat = essai.analyzeAgainst(secret);
        
        for (int i = 0; i < 5; i++) {
            assertEquals("La lettre à l'index " + i + " devrait être ABSENT.", LetterStatus.ABSENT, resultat[i]);
        }
    }

    @Test
    public void testAnalyzeAgainst_CasMixte() {
        // Mot secret : T A B L E
        Word secret = new Word("table");
        // Essai :      T O I L E
        Word essai = new Word("toile"); 
        
        LetterStatus[] resultat = essai.analyzeAgainst(secret);
        
        // Vérification lettre par lettre
        assertEquals(LetterStatus.OK, resultat[0]);      // T est bien placé
        assertEquals(LetterStatus.ABSENT, resultat[1]);  // O est absent
        assertEquals(LetterStatus.ABSENT, resultat[2]);  // I est absent
        assertEquals(LetterStatus.OK, resultat[3]);      // L est bien placé
        assertEquals(LetterStatus.OK, resultat[4]);      // E est bien placé
    }

    @Test
    public void testAnalyzeAgainst_LettresMalPlacees() {
        // Mot secret : P O U L E
        Word secret = new Word("poule");
        // Essai :      L O U P E
        Word essai = new Word("loupe"); 
        
        LetterStatus[] resultat = essai.analyzeAgainst(secret);
        
        assertEquals(LetterStatus.PRESENT, resultat[0]); // L est dans POULE mais pas au début
        assertEquals(LetterStatus.OK, resultat[1]);      // O est bien placé
        assertEquals(LetterStatus.OK, resultat[2]);      // U est bien placé
        assertEquals(LetterStatus.PRESENT, resultat[3]); // P est dans POULE mais pas ici
        assertEquals(LetterStatus.OK, resultat[4]);      // E est bien placé
    }
}