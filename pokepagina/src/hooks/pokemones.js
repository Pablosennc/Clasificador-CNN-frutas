import { useEffect, useState } from "react";

export function usePokemons(limit = 151) {
  const [pokemons, setPokemons] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function fetchData() {
      const res = await fetch(`https://pokeapi.co/api/v2/pokemon?limit=${limit}`);
      const data = await res.json();

      
      const detailed = await Promise.all(
        data.results.map(async (p) => {
          const res = await fetch(p.url);
          return res.json();
        })
      );

      setPokemons(detailed);
      setLoading(false);
    }

    fetchData();
  }, [limit]);

  return { pokemons, loading };
}
