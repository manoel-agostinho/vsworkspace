# -*- coding: utf-8 -*-
"""Simulado de inglês, 6º ano: 100 questões."""

import random

SIMULADO = []


def add(assunto, items):
    for enun, alts, gab in items:
        SIMULADO.append({"enunciado": enun, "alts": alts, "gab": gab, "assunto": assunto})


add("Healthy and unhealthy free time", [
("Which activity is usually healthy?", ["Staying awake all night.", "Playing volleyball.", "Skipping every meal.", "Never moving."], "B"),
("Free time is time when you:", ["are only in a test.", "can choose an activity.", "cannot rest.", "must stay at school."], "B"),
("Too much screen time can be unhealthy because it can replace:", ["sleep and movement.", "all sports forever, even short play.", "water as a planet.", "maps."], "A"),
("A hobby is:", ["an activity you enjoy.", "a continent.", "a type of rock.", "a punishment."], "A"),
("Which habit is healthier?", ["Playing outside and then resting.", "Playing until 4 a.m.", "No water during sport.", "No sleep."], "A"),
("Reading in free time is:", ["good for the mind.", "always unhealthy.", "a planet.", "an animal class."], "A"),
])

add("Healthy routine and eating habits", [
("A routine is:", ["what you do every day.", "a planet.", "a map scale.", "an animal."], "A"),
("A healthy drink during the day is:", ["water.", "only soda.", "only coffee for a child, all day.", "no drink."], "A"),
("Breakfast is important because:", ["it gives energy in the morning.", "it replaces sleep.", "it is a map.", "it is a right against food."], "A"),
("Choose the correct sentence.", ["I have breakfast in the morning.", "I breakfast morning have.", "Breakfast I have morning the.", "I having breakfast always yesterday."], "A"),
("Good eating habits include:", ["fruit and vegetables.", "only candy.", "skipping lunch every day.", "no water."], "A"),
("A balanced routine includes:", ["food, study, rest and sleep.", "no food and no sleep.", "screen all night.", "sport with no rest."], "A"),
])

add("Individualism and collectivism", [
("Individualism focuses on:", ["the person.", "only the group.", "only planets.", "only maps."], "A"),
("Collectivism focuses on:", ["the group.", "only one person's wishes.", "only screens.", "only inventions."], "A"),
("A community garden is:", ["more collective.", "a planet.", "an animal class.", "a private secret."], "A"),
("A private bedroom is closer to:", ["individual space.", "collectivism.", "the Solar System.", "a map legend."], "A"),
("Which sentence shows collectivism?", ["We share the work.", "Only my idea matters.", "I never help.", "The group is not important."], "A"),
("Cleaning the classroom together is:", ["a collective action.", "a planet.", "a type of rock.", "only an individual sport."], "A"),
])

add("Three sectors of the economy", [
("The primary sector:", ["takes materials from nature.", "only offers services.", "only draws maps.", "studies only planets."], "A"),
("A rice farmer works in the:", ["primary sector.", "secondary sector.", "tertiary sector.", "Solar System."], "A"),
("A shoe factory works in the:", ["secondary sector.", "primary sector.", "tertiary sector.", "no sector."], "A"),
("A doctor works in the:", ["tertiary sector.", "primary sector.", "secondary sector.", "animal class."], "A"),
("Fishing is:", ["primary.", "tertiary.", "a season.", "a map title."], "A"),
("Mining iron is:", ["primary.", "tertiary.", "a human right only.", "a compass."], "A"),
("A school offers a service, so it is:", ["tertiary.", "primary.", "secondary.", "a planet."], "A"),
])

add("Eating habits: past and present", [
("Eating habits are:", ["food choices and the way people eat.", "only sports.", "only planets.", "only maps."], "A"),
("In the past, many families:", ["cooked at home.", "ordered food only by app.", "never cooked.", "ate only in front of phones."], "A"),
("Fast food is more common:", ["today.", "only before fire, as a rule.", "only on the Moon.", "only in legends of maps."], "A"),
("Seasonal food is food:", ["available in a certain season.", "that comes only as candy.", "that is a planet.", "that is a toy."], "A"),
("Processed food is often:", ["changed in a factory and packaged.", "a fruit just picked, always.", "only water.", "a mammal."], "A"),
("Compare means:", ["see similarities and differences.", "erase the past.", "draw only a map.", "name only a planet."], "A"),
])

add("Animal classes", [
("A dog is a:", ["mammal.", "bird.", "fish.", "reptile."], "A"),
("Birds have:", ["feathers.", "gills only.", "no body.", "only fur."], "A"),
("A snake is a:", ["reptile.", "bird.", "mammal.", "amphibian."], "A"),
("A frog is an:", ["amphibian.", "bird.", "mammal.", "star."], "A"),
("Fish breathe with:", ["gills.", "feathers.", "wings.", "fur."], "A"),
("A whale is a mammal because it:", ["feeds babies with milk.", "has feathers.", "has dry scales.", "is a fish."], "A"),
("A penguin is a:", ["bird.", "fish.", "reptile.", "mammal."], "A"),
])

add("Indigenous peoples in Brazil", [
("Indigenous peoples are:", ["the original peoples of Brazil.", "only tourists.", "only animals.", "only inventions."], "A"),
("Support means:", ["respect their land and rights.", "invade their land.", "joke about their culture.", "decide everything in their place."], "A"),
("Their cultures should be treated:", ["with respect.", "as a joke.", "as if they did not exist.", "as only a costume."], "A"),
("Indigenous communities should:", ["decide about their own future.", "have no voice.", "leave every right.", "be ignored."], "A"),
("A stereotype is:", ["a fixed and often false idea.", "a type of fish.", "a healthy breakfast.", "a compass."], "A"),
("Fair buying of a craft means:", ["a fair price and respect for the maker.", "taking it without permission.", "saying the culture is not important.", "copying the art and hiding the origin."], "A"),
])

add("Concrete and abstract", [
("A river is:", ["concrete.", "abstract.", "only a feeling.", "only an idea."], "A"),
("Freedom is:", ["abstract.", "concrete.", "a rock.", "a fish."], "A"),
("Which word is abstract?", ["friendship", "house", "tree", "book"], "A"),
("Which word is concrete?", ["city", "peace", "love", "happiness"], "A"),
("Fear is:", ["abstract.", "a continent.", "a factory.", "a compass."], "A"),
("A map is:", ["concrete.", "only a feeling.", "abstract like hope.", "a verb tense."], "A"),
])

add("Inventions and materials", [
("An invention is:", ["something created to solve a problem.", "only a wild animal.", "only a feeling.", "a weekday."], "A"),
("The wheel is:", ["an invention.", "a mammal.", "a season.", "a right only."], "A"),
("Which word is a material?", ["wood", "freedom", "Monday", "friendship"], "A"),
("Glass is often:", ["transparent.", "a mammal.", "a continent.", "a tense."], "A"),
("Rubber in tires can be:", ["flexible.", "a bird.", "a right.", "a scale of maps."], "A"),
("A computer is:", ["an invention.", "an amphibian.", "a compass rose.", "a forest only."], "A"),
])

add("Games, toys and changes", [
("Marbles are:", ["a traditional game.", "a planet.", "a type of fish.", "a sector only."], "A"),
("Video games are more common:", ["in the present.", "before electricity, for every child.", "only in maps.", "only for fish."], "A"),
("To compare games, look at:", ["rules, materials and place.", "only the sky color.", "only a continent name.", "only animal classes."], "A"),
("An outdoor game happens:", ["outside.", "only inside a phone.", "only on Mars.", "only under every ocean."], "A"),
("A similarity between past and present games is:", ["people still play and follow rules.", "nobody plays today.", "games never had rules.", "games are only food."], "A"),
("The internet changed games because people can:", ["play with others far away.", "never play again.", "make rules illegal.", "turn toys into animals."], "A"),
])

add("Human rights", [
("Human rights belong to:", ["every person.", "only rich people.", "only adults.", "only one country."], "A"),
("The right to education means people should be able to:", ["study.", "have no school.", "read only if they are rich.", "ignore children."], "A"),
("Equality means:", ["fair treatment and respect.", "some people are not human.", "rights for only one group.", "children have no rights."], "A"),
("Children have the right to:", ["study, play and be safe.", "no food and no school.", "work all day with no rest.", "no name."], "A"),
("Discrimination is:", ["treating someone worse because of who the person is.", "a healthy sport.", "a rock.", "rotation."], "A"),
("Respect in a discussion means:", ["listening and not attacking the person.", "insulting.", "ignoring every opinion.", "saying rights are a joke."], "A"),
])

add("Maps", [
("A map is:", ["a drawing of a place.", "a type of food.", "an animal class.", "only a feeling."], "A"),
("The title says:", ["what the map shows.", "only the river name, always.", "nothing.", "the animal class."], "A"),
("The legend explains:", ["colors and symbols.", "only Mars weather.", "game rules.", "human rights only."], "A"),
("The scale shows:", ["map distance and real distance.", "only the author's name.", "the animal class.", "the breakfast menu."], "A"),
("The compass rose shows:", ["directions.", "only population.", "only food.", "only toys."], "A"),
("North is a:", ["direction.", "mammal.", "human right.", "plastic type."], "A"),
])

add("Solar System", [
("The center of the Solar System is the:", ["Sun.", "Moon.", "Earth.", "Mars."], "A"),
("The Solar System has:", ["eight planets.", "three planets.", "twelve planets.", "one planet."], "A"),
("Earth is the:", ["third planet from the Sun.", "first planet.", "largest planet.", "only star."], "A"),
("The Moon is:", ["Earth's natural satellite.", "a star.", "the Sun.", "a continent."], "A"),
("The Sun is a:", ["star.", "planet.", "moon.", "map."], "A"),
("Jupiter is:", ["a giant planet.", "Earth's moon.", "a star in the center.", "a small rocky planet like Mercury."], "A"),
("Planets shine because they:", ["reflect the Sun's light.", "are stars.", "make sunlight.", "are maps."], "A"),
])

add("Rotation and revolution", [
("Rotation is movement:", ["around Earth's axis.", "around the Moon only.", "away from the Solar System.", "only in winter."], "A"),
("One rotation takes about:", ["24 hours.", "365 days.", "one hour.", "ten years."], "A"),
("Day and night happen because of:", ["rotation.", "map legends.", "human rights.", "toys."], "A"),
("Revolution is movement:", ["around the Sun.", "around the axis only.", "around a classroom.", "inside a factory."], "A"),
("One revolution takes about:", ["365 days.", "24 hours.", "one week.", "one hour."], "A"),
("Seasons are related to:", ["Earth's tilt and revolution.", "only map colors.", "only plastic toys.", "only animal classes."], "A"),
])

add("Earth and life", [
("Earth can sustain life because it has:", ["water, air and a suitable temperature.", "no water and no air.", "only plastic.", "only maps."], "A"),
("The atmosphere is:", ["the layer of gases around Earth.", "the center of the Sun.", "a toy.", "a right only."], "A"),
("Many living things need oxygen to:", ["breathe.", "become planets.", "replace all water.", "draw maps."], "A"),
("Living things need:", ["water.", "no water.", "only plastic.", "only screens."], "A"),
("Sunlight gives Earth:", ["light and energy.", "only darkness.", "only plastic.", "only rights."], "A"),
("A suitable temperature is:", ["not too hot and not too cold for life.", "always boiling.", "always frozen everywhere.", "no temperature."], "A"),
])

add("Ecology and society", [
("Ecology studies:", ["living things and the environment.", "only video games.", "only map titles.", "only tenses."], "A"),
("The environment includes:", ["air, water, soil, plants and animals.", "only phones.", "only factories.", "only abstract words."], "A"),
("Pollution is:", ["harmful waste in air, water or soil.", "a healthy habit.", "a bird.", "a compass."], "A"),
("Recycling means:", ["using materials again.", "throwing trash in the river.", "cutting every tree.", "ignoring waste."], "A"),
("Cutting a forest without care can:", ["destroy habitats.", "create oxygen immediately.", "clean every river.", "stop pollution alone."], "A"),
("A collective action is:", ["a class cleaning a riverbank together.", "throwing trash in the river.", "hiding pollution.", "saying nature does not matter."], "A"),
("Society deals with the environment when it:", ["makes choices, habits and laws about nature.", "ignores every river.", "says ecology is only a game.", "stops studying living things."], "A"),
])


def _espalhar():
    letras = "ABCD"
    rng = random.Random(8)
    destinos = [i % 4 for i in range(len(SIMULADO))]
    rng.shuffle(destinos)
    for item, destino in zip(SIMULADO, destinos):
        atual = letras.index(item["gab"])
        correta = item["alts"][atual]
        outras = [alt for j, alt in enumerate(item["alts"]) if j != atual]
        novas = outras[:]
        novas.insert(destino, correta)
        item["alts"] = novas
        item["gab"] = letras[destino]


_espalhar()
