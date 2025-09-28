import { Image, Badge, Group, Stack, Text, Card, Button } from "@mantine/core";
import {colores} from "../const/types.js";

function PokeCard({name, Img, Type1,Type2}) {
    return (
        <Card maw={"550px"} withBorder color={"white"}>
            <Card.Section>
                <Image src={Img} alt={name}/>
            </Card.Section>
            <Stack gap={"md"} pt={"md"}>
                <Group justify="space-between">
                    <Text fw={"bold"}> {name}</Text>
                    <Badge color={colores[Type1] || "gray"}> {Type1}</Badge>
                    <Badge color={colores[Type2] || "gray"}> {Type2}</Badge>
                </Group>
                <Button
                    variant="filled"
                    color={"blue.7"} 
                    onClick={() => {window.open(`https://www.wikidex.net/wiki/${name}`)}}
                >Conocer más</Button>
                
            </Stack>


        </Card>
        
    )

}

export default PokeCard;