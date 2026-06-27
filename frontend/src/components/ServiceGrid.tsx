import { type Conversion } from "../constants/conversions";

type Props = {
    services: Conversion[];
    sourceFormat: string;
    onSelect: (
        target: string
    ) => void;
};

export default function ServiceGrid({
    services,
    sourceFormat,
    onSelect
}: Props) {

    return (

        <div className="service-grid">

            {services.map(service => (
                <button
                    className={`service-btn ${sourceFormat}`}
                    key={service.label}
                    onClick={() =>
                        onSelect(
                            service.target
                        )
                    }
                    style={{
                        height: 90,
                        fontSize: 18,
                        cursor: "pointer"
                    }}

                >

                    {service.label}

                </button>
            ))}
        </div>

    );
}