#include <cstdlib>
#include <iostream>
#include <string>

#include "Commutativity.h"
#include "ConnectivityTest_accuracy.h"
#include "DistributivityTest_accuracy.h"
#include "Tests.h"
#include "calculate_membership_queries_number_to_mock_equivalent_query.h"
#include "elimination_test_accuracy.h"


void run_blind_teacher_experiment()
{
    std::cout << "==========================================================\n";
    std::cout << "Blind Teacher Experiment\n";
    std::cout << "==========================================================\n";
    std::cout << "\n";
    std::cout << "Goal: Determine how many random membership queries are needed\n";
    std::cout << "to simulate an equivalence query with a given confidence level.\n";
    std::cout << "\n";
    std::cout << "Method: For each state count, we generate pairs of non-equivalent\n";
    std::cout << "random tree automata and measure how many random trees we need to\n";
    std::cout << "test before finding a counterexample (a tree accepted by one but\n";
    std::cout << "not the other). We repeat this many times and report percentiles.\n";
    std::cout << "\n";
    std::cout << "Interpretation: If the table says '150' at 90% for 20 states,\n";
    std::cout << "it means that testing 150 random trees is enough to find a\n";
    std::cout << "counterexample in 90% of cases when the automata differ.\n";
    std::cout << "\n";
    std::cout << "Parameters:\n";

    const int MAX_TREE_DEPTH     = 100;
    const int MAX_QUERIES_BUDGET = 100000000;
    const int NUM_TRIALS         = 200;

    std::cout << "  - Max tree depth: " << MAX_TREE_DEPTH << "\n";
    std::cout << "  - Trials per state count: " << NUM_TRIALS << "\n";
    std::cout << "  - Max queries budget: " << MAX_QUERIES_BUDGET << "\n";
    std::cout << "==========================================================\n\n";

    std::vector<int> state_counts = { 5, 10, 15, 20, 25, 30, 35, 40, 45, 50 };

    auto results = mem_queries_to_eq::run_full_experiment(state_counts,
                                                          NUM_TRIALS,         // num_trials
                                                          MAX_QUERIES_BUDGET, // max_queries_budget
                                                          MAX_TREE_DEPTH      // max_tree_depth
    );

    std::cout << "\n==========================================================\n";
    std::cout << "Summary Table: Queries needed for confidence level\n";
    std::cout << "==========================================================\n";
    std::cout << std::format("{:<10} {:>10} {:>10} {:>10} {:>10}\n", "States", "70%", "80%", "90%", "99%");
    std::cout << "----------------------------------------------------------\n";

    for (const auto& r : results)
    {
        std::cout << std::format("{:<10} {:>10} {:>10} {:>10} {:>10}\n",
                                 r.num_states,
                                 r.queries_for_70_percent,
                                 r.queries_for_80_percent,
                                 r.queries_for_90_percent,
                                 r.queries_for_99_percent);
    }

    std::cout << "==========================================================\n";
}


static void run_batches(const char* name, int batches, void (*fn)())
{
    for (int i = 0; i < batches; ++i)
    {
        std::cout << "\n=== " << name << " batch " << (i + 1) << "/" << batches << " ===\n";
        fn();
    }
}


int main(int argc, char** argv)
{
    std::cout.setf(std::ios::unitbuf);

    // Usage:
    //   LstarDTFA_accuracy.exe                         -> all three suites (default sizes)
    //   LstarDTFA_accuracy.exe connectivity 8
    //   LstarDTFA_accuracy.exe distributivity 8
    //   LstarDTFA_accuracy.exe elimination 8
    //   LstarDTFA_accuracy.exe all 8
    std::string suite   = "all";
    int         batches = 8;

    if (argc >= 2)
    {
        suite = argv[1];
    }
    if (argc >= 3)
    {
        batches = std::max(1, std::atoi(argv[2]));
    }

    if (suite == "connectivity" || suite == "associativity")
    {
        run_batches("Connectivity", batches, test::ConnectivityTest);
    }
    else if (suite == "distributivity")
    {
        run_batches("Distributivity", batches, test::DistributivityTest);
    }
    else if (suite == "elimination")
    {
        run_batches("Elimination", batches, test::EliminationTest);
    }
    else if (suite == "all")
    {
        run_batches("Connectivity", batches, test::ConnectivityTest);
        run_batches("Distributivity", batches, test::DistributivityTest);
        run_batches("Elimination", batches, test::EliminationTest);
    }
    else
    {
        std::cerr << "Unknown suite '" << suite
                  << "'. Use: connectivity | distributivity | elimination | all\n";
        return 1;
    }

    return 0;
}
