import { Container, Loader, SimpleGrid } from '@mantine/core';
import Header from '../components/Header';
import PokeCard from '../components/PokeCard';
import { usePokemons } from '../hooks/pokemones';
import {colores} from "../const/types";

function App() {
  const { pokemons, loading } = usePokemons(151);

  if (loading) return (
    <>
      <Header />
      <Container size="lg" pt="xl" style={{ textAlign: 'center' }}>
        <Loader color="blue" size="xl" />
      </Container>
    </>
  );



  return (
    <>
    <Header />
    <Container size="lg" pt="xl">
      <SimpleGrid cols={3} spacing="lg" breakpoints={[{ maxWidth: 768, cols: 1 }]}>
        {pokemons.map((p) => {
          const img = p.sprites?.front_default
              || `https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/${p.id}.png`;
          const type1 = [p.types && p.types.length > 0 ? p.types[0].type.name : 'Unknown'];
          const type2 = [p.types && p.types.length > 1 ? p.types[1].type.name : 'None'];

    return (
      <PokeCard
        key={p.id}
          name={p.name}
          Img={img}
          Type1={type1}
          Type2={type2}
          />
          );
    })}
        </SimpleGrid>
      </Container>
    </>
  );
}

export default App;