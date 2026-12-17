#include <array>
#include <iostream>
#include <stdexcept>
#include <string>

// Clasa de bază stabilește operația pe care trebuie să o ofere un evaluator.
class Evaluator {
public:
    virtual std::string evalueaza(
        const std::string& secret,
        const std::string& incercare
    ) const = 0;

    virtual ~Evaluator() = default;
};

// Clasa derivată implementează regulile Wordle.
class EvaluatorWordle : public Evaluator {
public:
    std::string evalueaza(
        const std::string& secret,
        const std::string& incercare
    ) const override {
        if (!esteValid(secret) || !esteValid(incercare)) {
            throw std::invalid_argument(
                "Foloseste exact cinci litere mari A-Z pentru fiecare cuvant."
            );
        }

        // V = verde, G = galben, _ = gri.
        std::string rezultat(5, '_');
        std::array<int, 26> ramase{};

        // Mai întâi rezervăm literele aflate pe pozițiile corecte.
        for (std::size_t i = 0; i < secret.size(); ++i) {
            if (incercare[i] == secret[i]) {
                rezultat[i] = 'V';
            } else {
                ++ramase[secret[i] - 'A'];
            }
        }

        // Fiecare literă rămasă din secret poate produce un singur galben.
        for (std::size_t i = 0; i < incercare.size(); ++i) {
            if (rezultat[i] == 'V') {
                continue;
            }

            int& disponibile = ramase[incercare[i] - 'A'];
            if (disponibile > 0) {
                rezultat[i] = 'G';
                --disponibile;
            }
        }

        return rezultat;
    }

private:
    static bool esteValid(const std::string& cuvant) {
        if (cuvant.size() != 5) {
            return false;
        }
        for (char litera : cuvant) {
            if (litera < 'A' || litera > 'Z') {
                return false;
            }
        }
        return true;
    }
};

int main(int argc, char* argv[]) {
    if (argc != 3) {
        std::cerr << "Utilizare: motor_wordle.exe SECRET INCERCARE\n";
        return 1;
    }

    try {
        EvaluatorWordle wordle;
        const Evaluator& evaluator = wordle;

        // Apel prin clasa de bază: metoda clasei derivate este aleasă la rulare.
        std::cout << evaluator.evalueaza(argv[1], argv[2]) << '\n';
    } catch (const std::invalid_argument& eroare) {
        std::cerr << eroare.what() << '\n';
        return 2;
    }

    return 0;
}
