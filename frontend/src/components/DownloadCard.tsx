type Props = {
  downloadUrl: string;
};

export default function DownloadCard({
  downloadUrl,
}: Props) {

  return (
    <a
      href={`http://localhost:8000${downloadUrl}`}
      target="_blank"
      rel="noreferrer"
    >
      Download File
    </a>
  );
}