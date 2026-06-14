
public class Main {

    public static void main(String[] args) {

        System.out.println("=== BIENVENUE DANS WORDLE ===");

        try {

            WordRepository repo = new WordRepository("wordset_bundle_etudiant/data/mots.json");
            Game wordle = new Game(repo);

            wordle.start();

        } catch (Exception e) {

            System.out.println("Erreur critique : Impossible de charger le dictionnaire de mots.");
            System.out.println("Détail de l'erreur : " + e.getMessage());
        }
    }
}