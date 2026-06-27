type Props = {
  formats: string[];
  value: string;
  onChange: (
    value: string
  ) => void;
};

export default function FormatSelector({
  formats,
  value,
  onChange
}: Props) {

  return (
    <select
      value={value}
      onChange={(e) =>
        onChange(e.target.value)
      }
    >

      <option value="">
        Select Format
      </option>

      {formats.map(
        (format) => (
          <option
            key={format}
            value={format}
          >
            {format.toUpperCase()}
          </option>
        )
      )}

    </select>
  );
}