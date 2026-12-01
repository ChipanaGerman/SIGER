/**
 * @file test_dominio.cpp
 * @brief Tests de la jerarquía OOP: polimorfismo, herencia, encapsulamiento.
 *
 * Ejecutar con: ./test_dominio
 */
#include <iostream>
#include <cassert>
#include <memory>
#include <vector>
#include <sstream>

#include "Vehiculo.h"
#include "Moto.h"
#include "Auto.h"
#include "Camion.h"
#include "Dron.h"
#include "VehiculoFactory.h"
#include "Paquete.h"
#include "PaqueteEstandar.h"
#include "PaqueteFragil.h"
#include "Repartidor.h"
#include "Pedido.h"
#include "IEstrategiaTarifa.h"

using namespace siger;

// ── Helpers ──────────────────────────────────────────────────────────
int testsPasados = 0;
int testsFallidos = 0;

#define ASSERT_TRUE(cond, msg) \
    if (!(cond)) { \
        std::cerr << "[FAIL] " << msg << " (linea " << __LINE__ << ")\n"; \
        ++testsFallidos; \
    } else { \
        std::cout << "[PASS] " << msg << "\n"; \
        ++testsPasados; \
    }

#define ASSERT_EQ(a, b, msg) ASSERT_TRUE((a) == (b), msg)
#define ASSERT_NEAR(a, b, eps, msg) ASSERT_TRUE(std::abs((a)-(b)) < (eps), msg)

// ── Test 1: Polimorfismo en Vehiculo ─────────────────────────────────
void test_polimorfismo_vehiculo() {
    std::cout << "\n=== Test: Polimorfismo Vehiculo ===\n";

    std::vector<std::shared_ptr<Vehiculo>> flotilla;
    flotilla.push_back(std::make_shared<Moto>("V1", "ABC-001", 15.0));
    flotilla.push_back(std::make_shared<Auto>("V2", "DEF-002", 100.0));
    flotilla.push_back(std::make_shared<Camion>("V3", "GHI-003", 2000.0));

    // Polimorfismo: cada vehículo calcula su propio costo
    double costoMoto   = flotilla[0]->calcularCosto(10.0, 3.0);
    double costoAuto   = flotilla[1]->calcularCosto(10.0, 3.0);
    double costoCamion = flotilla[2]->calcularCosto(10.0, 3.0);

    ASSERT_TRUE(costoMoto < costoAuto,   "Moto más barata que Auto para misma distancia/peso");
    ASSERT_TRUE(costoAuto < costoCamion, "Auto más barato que Camión para misma distancia/peso");

    // getTipo() polimórfico
    ASSERT_EQ(flotilla[0]->getTipo(), "Moto",   "getTipo() retorna 'Moto'");
    ASSERT_EQ(flotilla[1]->getTipo(), "Auto",   "getTipo() retorna 'Auto'");
    ASSERT_EQ(flotilla[2]->getTipo(), "Camion", "getTipo() retorna 'Camion'");

    // calcularTiempoEntrega() polimórfico (moto > auto > camión en velocidad)
    double tMoto   = flotilla[0]->calcularTiempoEntrega(10.0);
    double tAuto   = flotilla[1]->calcularTiempoEntrega(10.0);
    double tCamion = flotilla[2]->calcularTiempoEntrega(10.0);
    ASSERT_TRUE(tMoto < tAuto,   "Moto más rápida que Auto en tiempo de entrega");
    ASSERT_TRUE(tAuto < tCamion, "Auto más rápido que Camión en tiempo de entrega");

    // Encapsulamiento
    ASSERT_EQ(flotilla[0]->getId(), "V1", "getId() encapsulado funciona");
    ASSERT_EQ(flotilla[0]->getEstado(), EstadoVehiculo::DISPONIBLE, "Estado inicial DISPONIBLE");
    flotilla[0]->setEstado(EstadoVehiculo::EN_RUTA);
    ASSERT_EQ(flotilla[0]->getEstado(), EstadoVehiculo::EN_RUTA, "setEstado() y getEstado() funcionan");
}

// ── Test 2: puedeCargar() polimórfico ────────────────────────────────
void test_capacidad_vehiculo() {
    std::cout << "\n=== Test: Capacidad de Carga ===\n";

    auto moto   = std::make_shared<Moto>("V1", "ABC-001", 15.0);
    auto camion = std::make_shared<Camion>("V2", "GHI-002", 2000.0);

    ASSERT_TRUE(moto->puedeCargar(10.0),    "Moto puede cargar 10 kg (< 15 kg cap)");
    ASSERT_TRUE(!moto->puedeCargar(20.0),   "Moto no puede cargar 20 kg (> 15 kg cap)");
    ASSERT_TRUE(camion->puedeCargar(1500.0),"Camión puede cargar 1500 kg");
    ASSERT_TRUE(!moto->puedeCargar(0.0),    "No se puede cargar 0 kg");
    ASSERT_TRUE(!moto->puedeCargar(-5.0),   "No se puede cargar peso negativo");
}

// ── Test 3: Polimorfismo en Paquete ──────────────────────────────────
void test_polimorfismo_paquete() {
    std::cout << "\n=== Test: Polimorfismo Paquete ===\n";

    std::vector<std::shared_ptr<Paquete>> paquetes;
    paquetes.push_back(std::make_shared<PaqueteEstandar>("P1", "Libro", 1.5, "Calle A", 3));
    paquetes.push_back(std::make_shared<PaqueteFragil>("P2", "Jarron", 0.8, "Calle B", 500.0));

    // getTipo() polimórfico
    ASSERT_EQ(paquetes[0]->getTipo(), "Estándar", "getTipo() Estándar correcto");
    ASSERT_EQ(paquetes[1]->getTipo(), "Frágil",   "getTipo() Frágil correcto");

    // requiereManejoEspecial() polimórfico
    ASSERT_TRUE(!paquetes[0]->requiereManejoEspecial(), "Estándar no requiere manejo especial");
    ASSERT_TRUE(paquetes[1]->requiereManejoEspecial(),  "Frágil SÍ requiere manejo especial");

    // calcularPrioridad() — Frágil tiene prioridad mayor
    ASSERT_TRUE(paquetes[1]->calcularPrioridad() >= paquetes[0]->calcularPrioridad(),
                "Frágil tiene prioridad >= Estándar");

    // Encapsulamiento: estado
    ASSERT_EQ(paquetes[0]->getEstado(), EstadoPaquete::PENDIENTE, "Estado inicial PENDIENTE");
    paquetes[0]->setEstado(EstadoPaquete::EN_TRANSITO);
    ASSERT_EQ(paquetes[0]->getEstado(), EstadoPaquete::EN_TRANSITO, "setEstado cambia correctamente");
    ASSERT_EQ(paquetes[0]->getEstadoStr(), "EN TRÁNSITO", "getEstadoStr() retorna texto correcto");
}

// ── Test 4: Repartidor ───────────────────────────────────────────────
void test_repartidor() {
    std::cout << "\n=== Test: Repartidor ===\n";

    auto vehiculo   = std::make_shared<Moto>("V1", "ABC-001", 15.0);
    auto repartidor = std::make_shared<Repartidor>("R001", "Carlos Quispe", vehiculo);

    ASSERT_EQ(repartidor->getEstado(), EstadoRepartidor::LIBRE, "Repartidor inicial LIBRE");
    ASSERT_TRUE(!repartidor->tienePedidosPendientes(), "Sin pedidos al inicio");

    // Crear pedido y asignar
    auto paquete = std::make_shared<PaqueteEstandar>("P1", "Zapatos", 2.0, "Av. Dolores 123", 1);
    auto pedido  = std::make_shared<Pedido>("PED-001", paquete, "Almacén Central", "Av. Dolores 123", 5.0);

    bool asignado = repartidor->asignarPedido(pedido);
    ASSERT_TRUE(asignado, "Pedido asignado exitosamente (peso dentro de capacidad)");
    ASSERT_EQ(repartidor->getEstado(), EstadoRepartidor::EN_REPARTO, "Estado EN_REPARTO tras asignación");
    ASSERT_TRUE(repartidor->tienePedidosPendientes(), "Tiene pedidos pendientes");

    // Intentar asignar paquete que excede capacidad
    auto paquetePesado = std::make_shared<PaqueteEstandar>("P2", "Nevera", 50.0, "Calle X", 5);
    auto pedidoPesado  = std::make_shared<Pedido>("PED-002", paquetePesado, "Almacén", "Calle X", 3.0);
    bool asignadoPesado = repartidor->asignarPedido(pedidoPesado);
    ASSERT_TRUE(!asignadoPesado, "Pedido con peso excesivo NO se asigna a Moto");

    // Completar pedido
    repartidor->completarPedidoActual();
    ASSERT_EQ(repartidor->getTotalEntregasCompletadas(), 1, "1 entrega completada");
    ASSERT_EQ(repartidor->getEstado(), EstadoRepartidor::LIBRE, "Repartidor LIBRE tras completar");
    ASSERT_EQ(pedido->getEstado(), EstadoPedido::COMPLETADO, "Pedido marcado como COMPLETADO");
    ASSERT_EQ(paquete->getEstado(), EstadoPaquete::ENTREGADO, "Paquete marcado como ENTREGADO");
}

// ── Test 5: Prioridad paquete urgente ────────────────────────────────
void test_prioridad_urgente() {
    std::cout << "\n=== Test: Prioridad Paquetes ===\n";

    // Paquete normal (3 días)
    auto normal  = std::make_shared<PaqueteEstandar>("P1", "Ropa", 2.0, "Dir A", 3);
    // Paquete urgente (1 día)
    auto urgente = std::make_shared<PaqueteEstandar>("P2", "Medicina", 2.0, "Dir B", 1);
    // Paquete frágil valioso
    auto fragil  = std::make_shared<PaqueteFragil>("P3", "Laptop", 1.5, "Dir C", 2000.0);

    ASSERT_TRUE(urgente->calcularPrioridad() > normal->calcularPrioridad(),
                "Urgente (1 día) tiene mayor prioridad que normal (3 días)");
    ASSERT_TRUE(fragil->calcularPrioridad() >= urgente->calcularPrioridad(),
                "Frágil valioso tiene prioridad >= urgente");
    ASSERT_TRUE(fragil->calcularPrioridad() == 10,
                "Frágil de alto valor alcanza prioridad máxima 10");
}

// ── Test 6: Patrón Strategy (GoF) en Tarifas ─────────────────────────
void test_estrategias_tarifa_strategy() {
    std::cout << "\n=== Test: Patrón Strategy (GoF) para Tarifas ===\n";

    TarifaEstandarStrategy estrategiaEstandar;
    TarifaFragilStrategy   estrategiaFragil;
    TarifaPesadaStrategy   estrategiaPesada;

    // Distancia: 10 km, Peso: 4 kg, no frágil
    double costoEst = estrategiaEstandar.calcularTarifa(10.0, 4.0, false);
    ASSERT_NEAR(costoEst, 4.00 + 10.0 * 1.20, 0.01, "Tarifa estándar calculada correctamente (S/. 16.00)");

    // Frágil con seguro
    double costoFra = estrategiaFragil.calcularTarifa(10.0, 4.0, true);
    ASSERT_TRUE(costoFra > costoEst, "Tarifa frágil con póliza es mayor a estándar");

    // Carga pesada (Camión)
    double costoPes = estrategiaPesada.calcularTarifa(10.0, 80.0, false);
    ASSERT_TRUE(costoPes > costoFra, "Tarifa pesada de 80kg es mayor a frágil");

    // Verificar integración en Pedido
    auto paq = std::make_shared<PaqueteEstandar>("P99", "Caja", 3.0, "Av. Dolores", 2);
    Pedido pedido("PED-999", paq, "Plaza de Armas", "Av. Dolores", 5.0, "Moto");

    ASSERT_TRUE(pedido.getCostoEnvio() > 0.0, "Pedido calcula costo automáticamente con Strategy");
    pedido.setCostoEnvio(25.50);
    ASSERT_EQ(pedido.getCostoEnvio(), 25.50, "SetCostoEnvio manual funciona");
}

// ── Test 7: Capacidad y Validación de Volumen (Caso Plumas vs Moto/Auto) ──
void test_capacidad_volumen_plumas() {
    std::cout << "\n=== Test: Volumen y Capacidad (Retroalimentación Docente: 15kg plumas) ===\n";

    auto moto = std::make_shared<Moto>("M1", "MTO-001", 15.0, 0.04);
    auto autoVeh = std::make_shared<Auto>("A1", "AUT-001", 100.0, 0.40);
    auto camion = std::make_shared<Camion>("C1", "CAM-001", 2000.0, 8.00);

    // Caso planteado por la docente: 15 kg de plumas tienen un volumen considerable (ej. 0.18 m³ = 180 litros)
    const double pesoPlumas = 15.0; // En peso cabe en la moto (15kg <= 15kg)
    const double volPlumas  = 0.18; // En volumen NO cabe en la moto (0.18 > 0.04 m³)

    // 1. Verificación en Moto: rechaza por volumen a pesar de cumplir en peso
    ASSERT_TRUE(moto->puedeCargar(pesoPlumas), "Moto acepta 15kg si no se evalúa volumen");
    ASSERT_TRUE(!moto->puedeCargar(pesoPlumas, volPlumas), "Moto RECHAZA 15kg de plumas debido al exceso de volumen (0.18 m³ > 0.04 m³)");

    // 2. Verificación en Auto: acepta porque peso <= 100kg y volumen <= 0.40 m³
    ASSERT_TRUE(autoVeh->puedeCargar(pesoPlumas, volPlumas), "Auto ACEPTA 15kg de plumas (0.18 m³ <= 0.40 m³)");

    // 3. Verificación en Pedido: getTipoVehiculoRequerido() asigna automáticamente "Auto" y no "Moto"
    auto paqPlumas = std::make_shared<PaqueteEstandar>("P-PLUMAS", "15kg de plumas y plumon", pesoPlumas, "Yanahuara", 2, volPlumas);
    Pedido pedidoPlumas("PED-FEATHER", paqPlumas, "Plaza de Armas", "Yanahuara", 4.0, "");

    ASSERT_EQ(pedidoPlumas.getTipoVehiculoRequerido(), "Auto", "Pedido de plumas auto-requiere 'Auto' por restricción de volumen");

    // 4. Verificación de compatibilidad con esCompatibleCon
    ASSERT_TRUE(!pedidoPlumas.esCompatibleCon("Moto", 15.0, 0.04), "Pedido de plumas NO es compatible con Moto (excede volumen)");
    ASSERT_TRUE(pedidoPlumas.esCompatibleCon("Auto", 100.0, 0.40), "Pedido de plumas ES compatible con Auto");
    ASSERT_TRUE(pedidoPlumas.esCompatibleCon("Camion", 2000.0, 8.00), "Pedido de plumas ES compatible con Camión");

    // 5. Asignación a Repartidor con Moto falla, con Auto triunfa
    auto repMoto = std::make_shared<Repartidor>("R1", "Repartidor Moto", moto);
    auto repAuto = std::make_shared<Repartidor>("R2", "Repartidor Auto", autoVeh);

    auto pedShared = std::make_shared<Pedido>(pedidoPlumas);
    bool asignadoMoto = repMoto->asignarPedido(pedShared);
    ASSERT_TRUE(!asignadoMoto, "Repartidor con Moto no puede recibir el pedido de plumas por volumen");

    bool asignadoAuto = repAuto->asignarPedido(pedShared);
    ASSERT_TRUE(asignadoAuto, "Repartidor con Auto asigna con éxito el pedido de plumas");
}

// ── Test 8: Extensibilidad con Dron (Open-Closed Principle GoF) ──────
void test_extension_dron_ocp() {
    std::cout << "\n=== Test: Extensibilidad Dron (Open-Closed Principle) ===\n";

    // 1. Registro y creación con Factory Method
    FactoriaVehiculos::registrarDefaults();
    ASSERT_TRUE(FactoriaVehiculos::tieneRegistro("Dron"), "Fábrica de Dron registrada en FactoriaVehiculos");

    auto vehiculo = FactoriaVehiculos::crear("Dron", "D-01", "DRN-900", 3.0, 0.008);
    ASSERT_EQ(vehiculo->getTipo(), "Dron", "getTipo() retorna 'Dron'");
    ASSERT_EQ(vehiculo->getCapacidadKg(), 3.0, "Capacidad de peso del Dron es 3.0 kg");
    ASSERT_EQ(vehiculo->getCapacidadVolumenM3(), 0.008, "Capacidad de volumen del Dron es 0.008 m³ (8L)");

    // 2. Velocidad de vuelo y tiempo de entrega (80 km/h)
    double tEntrega = vehiculo->calcularTiempoEntrega(10.0);
    // 10 km a 80 km/h = 7.5 minutos
    ASSERT_NEAR(tEntrega, 7.5, 0.01, "Tiempo de vuelo 10 km a 80 km/h es 7.5 min");

    // 3. Capacidades y límites de carga
    ASSERT_TRUE(vehiculo->puedeCargar(1.5, 0.004), "Dron puede cargar muestra médica de 1.5 kg / 0.004 m³");
    ASSERT_TRUE(!vehiculo->puedeCargar(5.0, 0.004), "Dron RECHAZA paquete de 5.0 kg (> 3.0 kg cap)");
    ASSERT_TRUE(!vehiculo->puedeCargar(1.5, 0.020), "Dron RECHAZA paquete de 0.020 m³ (> 0.008 m³ cap)");

    // 4. Downcasting seguro y atributos específicos de aeronave
    auto dron = std::dynamic_pointer_cast<Dron>(vehiculo);
    ASSERT_TRUE(dron != nullptr, "Downcast seguro a clase concreta Dron exitoso");
    ASSERT_EQ(dron->getAltitudVueloM(), 80.0, "Altitud de vuelo predeterminada es 80 metros");
    ASSERT_EQ(dron->getBateriaPct(), 100, "Batería inicial al 100%");
    dron->setBateriaPct(85);
    ASSERT_EQ(dron->getBateriaPct(), 85, "Actualización de batería funciona");

    // 5. Integración con Repartidor y Pedido exclusivo de Dron
    auto repDron = std::make_shared<Repartidor>("R-DRN", "Agente Dron Autónomo", dron);
    auto paqVacuna = std::make_shared<PaqueteFragil>("PAQ-VAC", "Vacuna urgente", 1.2, "Hospital Goyeneche", 1500.0, 0.003);
    auto pedDron = std::make_shared<Pedido>("PED-AIR-1", paqVacuna, "Plaza de Armas", "Hospital Goyeneche", 3.2, "Dron");

    ASSERT_EQ(pedDron->getTipoVehiculoRequerido(), "Dron", "Pedido requiere vehículo 'Dron'");
    ASSERT_TRUE(pedDron->esCompatibleCon("Dron", 3.0, 0.008), "Pedido es compatible con Dron");
    ASSERT_TRUE(repDron->asignarPedido(pedDron), "Repartidor Dron recibe y asigna exitosamente el pedido");
    ASSERT_EQ(repDron->getEstado(), EstadoRepartidor::EN_REPARTO, "Estado pasa a EN_REPARTO");
}

// ── Main ─────────────────────────────────────────────────────────────
int main() {
    std::cout << "╔══════════════════════════════════════════╗\n";
    std::cout << "║   SIGER — Tests de Dominio OOP           ║\n";
    std::cout << "╚══════════════════════════════════════════╝\n";

    test_polimorfismo_vehiculo();
    test_capacidad_vehiculo();
    test_polimorfismo_paquete();
    test_repartidor();
    test_prioridad_urgente();
    test_estrategias_tarifa_strategy();
    test_capacidad_volumen_plumas();
    test_extension_dron_ocp();

    std::cout << "\n────────────────────────────────────────────\n";
    std::cout << "Resultados: " << testsPasados << " pasados, "
              << testsFallidos << " fallidos.\n";

    return testsFallidos == 0 ? 0 : 1;
}
