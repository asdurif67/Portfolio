import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public class Game {

    private String playerName;
    private Word secretWord;
    private List<Word> currentAttempts;
    private int maxAttempts;
    private WordRepository repository;
    private Scanner scanner;
    /**
     * 
     * @param repository initialise les 6 essais et le scanner pour l'utilisateur
     */
    public Game(WordRepository repository) {
        this.repository = repository;
        this.maxAttempts = 6;
        this.currentAttempts = new ArrayList<>();
        this.scanner = new Scanner(System.in);
    }
     
    public void start() {
        askPlayerName();
        this.secretWord = this.repository.getRandomWord();

        while (checkEndGame() == false) {
            displayGrid();
            Word tentative = getValidInput();
            this.currentAttempts.add(tentative);

        }
        displayGrid();

    }

    private void askPlayerName() {
        System.out.print("Entrer votre nom : ");
        this.playerName = this.scanner.nextLine();
        System.out.println("bonjour " + this.playerName);

    }

    private Word getValidInput() {
        while (true) {
            System.out.print("Entrer votre tentative : ");
            String saisie = this.scanner.nextLine();
            Word tentative = new Word(saisie);

            if (tentative.isValid()) {
                return tentative;

            } else {
                System.out.println("Erreur : le mot ne remplis pas les conditions. Reessayez");
            }

        }

    }

    private void displayGrid() {
        System.out.println("\n--- État de la partie ---");

        for (int i = 0; i < this.currentAttempts.size(); i++) {
            Word essai = this.currentAttempts.get(i);

            LetterStatus[] statuts = essai.analyzeAgainst(this.secretWord);

            System.out.print("Tentative " + (i + 1) + " : ");
            for (int j = 0; j < 5; j++) {
                System.out.print("[" + essai.getValue().toUpperCase().charAt(j) + "]");
            }
            System.out.println();

            System.out.print("              -> ");
            for (int j = 0; j < 5; j++) {
                System.out.print(statuts[j] + " ");
            }
            System.out.println();
        }

        int essaisRestants = this.maxAttempts - this.currentAttempts.size();
        for (int i = 0; i < essaisRestants; i++) {
            System.out.println("-> ******");
        }
        System.out.println("-------------------------\n");
    }

    private boolean checkEndGame() {
        if (this.currentAttempts.isEmpty()) {
            return false;
        }
        int indexDernier = this.currentAttempts.size() - 1;
        Word dernierEssai = this.currentAttempts.get(indexDernier);

        if (this.secretWord.getValue().equals(dernierEssai.getValue())) {
            System.out.println("Bravo : " + this.playerName + ":)");
            System.out.println("vous avez trouvé le mot en " + this.currentAttempts.size());
            return true;
        }
        if (this.currentAttempts.size() == this.maxAttempts) {
            System.out.println("Vous avez utilisé tous vos essais.");
            System.out.println("Partie perdue. Le mot secret était : " + this.secretWord.getValue());
            return true;

        }

        return false;
    }
}