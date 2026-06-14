import words.WordSet;
import words.JsonWordSet;

public class WordRepository {

    private WordSet wordSet;

    /**
     * 
     * @param filePath charge le fichier JSON
     * @throws Exception
     */
    public WordRepository(String filePath) throws Exception {

        this.wordSet = new JsonWordSet(filePath);

    }

    public Word getFixedWord(String fixedWord) {
        return new Word(fixedWord);
    }
    /**
     * 
     * @return pioche un mot au hasard dans la liste de mot 
     */
    public Word getRandomWord() {
        return new Word(this.wordSet.random());
    }
}