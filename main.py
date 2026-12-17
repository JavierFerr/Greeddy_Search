from src.greedy_search import (
    greedy_search_global,
    greedy_search_local,
    stations,
    needed_states,
)
import src.plot as plot


def main():
    search_state = greedy_search_global(stations.copy(), needed_states)
    stations_needed, _, _, covered_states = search_state
    coverage = len(covered_states & needed_states)

    print("\nResumen de la búsqueda ávida global")
    print(f"Estados necesarios: {len(needed_states)}")
    print(f"Estados cubiertos: {coverage}")
    print(f"Cobertura: {coverage / len(needed_states):.1%}")
    print(f"Estaciones utilizadas: {len(stations_needed)}")

    plot.plot_greedy_search_global(*search_state)

    num_uncovered_states = greedy_search_local(stations.copy(), needed_states)
    print("\nResumen de las búsquedas locales")
    print(f"Mejor resultado: {min(num_uncovered_states)} estados sin cubrir")
    print(
        "Resultado medio: "
        f"{sum(num_uncovered_states) / len(num_uncovered_states):.1f} estados sin cubrir"
    )
    print(f"Peor resultado: {max(num_uncovered_states)} estados sin cubrir")

    plot.plot_greedy_search_local(num_uncovered_states)


if __name__ == "__main__":
    main()
