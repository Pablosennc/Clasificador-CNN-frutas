import { Container, Title, AppShell } from "@mantine/core";

function Header() {
  return (
    <AppShell header={{ height: 60 }} padding="md">
      <AppShell.Header
        bg="blue.7"
        c="white"
        px="md"
        display="flex"
      >
        <Title order={1}>PokePaginaBlop</Title>
      </AppShell.Header>
      </AppShell>
  );
}

export default Header;
